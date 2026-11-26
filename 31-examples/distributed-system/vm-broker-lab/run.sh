#!/bin/bash
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
order="${FRAMEWORK_ORDER_VM:-framework-saga-order}"
stock="${FRAMEWORK_STOCK_VM:-framework-saga-stock}"
image="${FRAMEWORK_REDIS_IMAGE:-redis@sha256:6ab0b6e7381779332f97b8ca76193e45b0756f38d4c0dcda72dbb3c32061ab99}"
broker="framework-saga-broker-$$"
failure=${1:-stock}
case "$failure" in
    stock|redis|volume|sentinel|sentinel-quorum|relay|parallel-relay|aggregate-relay|consumer-order) ;;
    *) echo "Usage: $0 [stock|redis|volume|sentinel|sentinel-quorum|relay|parallel-relay|aggregate-relay|consumer-order]" >&2; exit 2 ;;
esac
[[ $# -le 1 ]] || exit 2
replica="$broker-replica"
network="$broker-net"
network_options=()
sentinels=()
for index in 1 2 3; do
    sentinels+=("$broker-sentinel-$index")
done
sentinel_mode=false
if [[ "$failure" == sentinel || "$failure" == sentinel-quorum ]]; then sentinel_mode=true; fi
broker_data="$broker-data"
order_dir=""
stock_dir=""

cleanup() {
    if [[ -n "$order_dir" ]]; then
        limactl shell "$order" -- rm -rf -- "$order_dir" >/dev/null 2>&1 || true
    fi
    if [[ -n "$stock_dir" ]]; then
        limactl shell "$stock" -- rm -rf -- "$stock_dir" >/dev/null 2>&1 || true
    fi
    if "$sentinel_mode"; then
        if [[ "$failure" == sentinel-quorum ]]; then
            docker unpause "${sentinels[@]:1}" >/dev/null 2>&1 || true
        fi
        docker rm -fv "$replica" "${sentinels[@]}" >/dev/null 2>&1 || true
    fi
    docker rm -fv "$broker" >/dev/null 2>&1 || true
    docker volume rm "$broker_data" >/dev/null 2>&1 || true
    if "$sentinel_mode"; then
        docker network rm "$network" >/dev/null 2>&1 || true
    fi
}

if [[ "$order" == "$stock" ]]; then
    echo "Order and Stock need distinct VM instances" >&2
    exit 1
fi

order_boot=$(limactl shell "$order" -- cat /proc/sys/kernel/random/boot_id)
stock_boot=$(limactl shell "$stock" -- cat /proc/sys/kernel/random/boot_id)
if [[ "$order_boot" == "$stock_boot" ]]; then
    echo "Order and Stock must have distinct guest kernels" >&2
    exit 1
fi
echo "distinct guest boot IDs verified"

wait_for_broker() {
    local attempt
    for attempt in {1..30}; do
        if docker exec "$broker" redis-cli ping 2>/dev/null | grep -qx PONG; then
            return 0
        fi
        sleep 1
    done
    docker logs "$broker" >&2
    return 1
}

redis_info() {
    docker exec "$broker" redis-cli INFO "$1" | tr -d '\r' | sed -n "s/^$2://p"
}

trap cleanup EXIT
redis_options=(--appendonly yes)
if [[ "$failure" != stock ]]; then
    redis_options+=(--appendfsync always)
fi
start_broker() {
    docker run -d ${network_options[@]+"${network_options[@]}"} --name "$broker" --mount "type=volume,src=$broker_data,dst=/data" \
        -p 127.0.0.1::6379 "$image" redis-server "${redis_options[@]}" >/dev/null
    local endpoint
    endpoint=$(docker port "$broker" 6379/tcp)
    port=${endpoint##*:}
    wait_for_broker
}

if "$sentinel_mode"; then
    docker network create "$network" >/dev/null
    network_options=(--network "$network")
fi
docker volume create "$broker_data" >/dev/null
start_broker
container_ip() {
    docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' "$1"
}

if "$sentinel_mode"; then
    primary_ip=$(container_ip "$broker")
    docker run -d --name "$replica" --network "$network" -p 127.0.0.1::6379 \
        "$image" redis-server --replicaof "$primary_ip" 6379 >/dev/null
    replica_ip=$(container_ip "$replica")
    down_after=2000
    if [[ "$failure" == sentinel-quorum ]]; then down_after=5000; fi
    for sentinel in "${sentinels[@]}"; do
        docker run -d --name "$sentinel" --network "$network" "$image" sh -ec '
            printf "port 26379\nsentinel monitor saga %s 6379 2\nsentinel down-after-milliseconds saga %s\nsentinel failover-timeout saga 15000\n" "$1" "$2" >/tmp/sentinel.conf
            exec redis-server /tmp/sentinel.conf --sentinel
        ' sh "$primary_ip" "$down_after" >/dev/null
    done
    for attempt in {1..30}; do
        if docker exec "${sentinels[0]}" redis-cli -p 26379 SENTINEL CKQUORUM saga 2>/dev/null |
            grep -q '^OK 3 usable Sentinels' &&
            docker exec "$replica" redis-cli INFO replication | tr -d '\r' |
            grep -qx 'master_link_status:up'; then
            break
        fi
        sleep 1
    done
    [[ "$attempt" -lt 30 ]]
fi
docker exec "$broker" redis-cli INFO server | tr -d '\r' | sed -n '/^redis_version:/p'
order_dir=$(limactl shell "$order" -- mktemp -d /var/tmp/framework-saga-order.XXXXXX)
stock_dir=$(limactl shell "$stock" -- mktemp -d /var/tmp/framework-saga-stock.XXXXXX)
for role in order stock; do
    if [[ "$role" == order ]]; then
        vm=$order
        directory=$order_dir
    else
        vm=$stock
        directory=$stock_dir
    fi
    limactl copy --backend=scp "$here/relay.py" "$here/worker.py" "$here/../order_saga.py" "$vm:$directory/"
done

worker() {
    local vm=$1 directory=$2 mode=$3
    limactl shell "$vm" -- env PYTHONDONTWRITEBYTECODE=1 python3 "$directory/worker.py" \
        "$mode" host.lima.internal "$port" "$directory/state.db"
}

wait_for_guest_broker() {
    local vm=$1 attempt
    for attempt in {1..30}; do
        if limactl shell "$vm" -- python3 -c '
import socket
import sys
with socket.create_connection(("host.lima.internal", int(sys.argv[1])), timeout=2) as conn:
    conn.sendall(b"*1\r\n$4\r\nPING\r\n")
    with conn.makefile("rb") as stream:
        sys.exit(stream.readline() != b"+PONG\r\n")
' "$port" >/dev/null 2>&1; then
            return 0
        fi
        sleep 1
    done
    echo "$vm cannot reach Redis on the published port $port" >&2
    return 1
}

if [[ "$failure" == relay || "$failure" == parallel-relay || "$failure" == aggregate-relay || "$failure" == consumer-order ]]; then
    relay_options=()
    if [[ "$failure" == parallel-relay ]]; then relay_options=(parallel); fi
    if [[ "$failure" == aggregate-relay || "$failure" == consumer-order ]]; then relay_options=(aggregate); fi
    relay() {
        local role=$1 action=$2 vm=$order directory=$order_dir
        if [[ "$role" == stock ]]; then
            vm=$stock
            directory=$stock_dir
        fi
        limactl shell "$vm" -- env PYTHONDONTWRITEBYTECODE=1 python3 "$directory/relay.py" \
            "$action" host.lima.internal "$port" "$directory/state.db" "$role" ${relay_options[@]+"${relay_options[@]}"}
    }
    expect_relay_crash() {
        local status=0
        relay "$@" || status=$?
        if [[ "$status" != 42 ]]; then
            echo "Expected $* to exit 42, got $status" >&2
            return 1
        fi
    }
    for pair in stock.commands:stock order.replies:order; do
        docker exec "$broker" redis-cli XGROUP CREATE "${pair%:*}" "${pair#*:}" 0 MKSTREAM | grep -qx OK
    done
    relay order prepare
    relay stock prepare
    [[ "$(docker exec "$broker" redis-cli XLEN stock.commands)" == 0 ]]
    if [[ "$failure" == consumer-order ]]; then
        relay order check-foreign
        relay stock check-foreign
    fi
    if [[ "$failure" == aggregate-relay ]]; then
        relay order check-gap
        relay stock check-gap
    fi
    if [[ "$failure" == parallel-relay || "$failure" == aggregate-relay || "$failure" == consumer-order ]]; then
        relay order compete
        if [[ "$failure" == consumer-order ]]; then
            relay stock interleave
            relay stock verify-incomplete
        fi
        relay stock consume
        relay stock compete
        if [[ "$failure" == consumer-order ]]; then
            relay order interleave
            relay order verify-incomplete
        fi
        relay order consume
        relay stock verify
        relay order verify
        exit 0
    fi
    expect_relay_crash order publish-crash
    relay order publish
    expect_relay_crash stock consume-crash
    [[ "$(docker exec "$broker" redis-cli XLEN order.replies)" == 0 ]]
    relay stock reclaim
    relay stock consume
    expect_relay_crash stock publish-crash
    relay stock publish
    expect_relay_crash order consume-crash
    relay order reclaim
    relay order consume
    relay stock verify
    relay order verify
    exit 0
fi

worker "$order" "$order_dir" publish
set +e
worker "$stock" "$stock_dir" crash
crash_status=$?
set -e
if [[ "$crash_status" != 42 ]]; then
    echo "Expected simulated crash exit 42, got $crash_status" >&2
    exit 1
fi
pending_entry() {
    # XPENDING detail fields: message ID, consumer, idle time, delivery count.
    docker exec "${1:-$broker}" redis-cli --raw XPENDING stock.commands stock - + 2 |
        awk 'NR != 3'
}
if [[ "$failure" == redis || "$failure" == volume ]]; then
    before=$(pending_entry)
    [[ "$before" =~ ^[0-9]+-[0-9]+$'\n'before-crash$'\n'1 ]]
    before_run=$(redis_info server run_id)
    [[ -n "$before_run" ]]
    docker kill --signal KILL "$broker" >/dev/null
    [[ "$(docker inspect -f '{{.State.Running}} {{.State.ExitCode}}' "$broker")" == "false 137" ]]
    if docker exec "$broker" redis-cli ping >/dev/null 2>&1; then
        echo "Expected broker to be down" >&2
        exit 1
    fi
    echo "redis: SIGKILL verified, exit 137"
    docker rm "$broker" >/dev/null
    if [[ "$failure" == volume ]]; then
        docker volume rm "$broker_data" >/dev/null
        if docker volume inspect "$broker_data" >/dev/null 2>&1; then
            echo "Expected original volume to be absent" >&2
            exit 1
        fi
        docker volume create "$broker_data" >/dev/null
        start_broker
        [[ "$(docker exec "$broker" redis-cli DBSIZE)" == 0 ]]
        echo "redis: original AOF volume deleted; replacement starts with zero keys"
        wait_for_guest_broker "$order"
        wait_for_guest_broker "$stock"
        worker "$order" "$order_dir" replay
        worker "$stock" "$stock_dir" redeliver
        worker "$order" "$order_dir" finish
        exit 0
    fi
    start_broker
    after_run=$(redis_info server run_id)
    [[ -n "$after_run" && "$after_run" != "$before_run" ]]
    [[ "$(redis_info persistence aof_enabled)" == 1 ]]
    [[ "$(docker exec "$broker" redis-cli --raw CONFIG GET appendfsync)" == $'appendfsync\nalways' ]]
    [[ "$(pending_entry)" == "$before" ]]
    wait_for_guest_broker "$stock"
    wait_for_guest_broker "$order"
    echo "redis: new process; AOF restored pending entry ${before%%$'\n'*}, owner before-crash, delivery count 1"
elif "$sentinel_mode"; then
    before=$(pending_entry)
    [[ "$before" =~ ^[0-9]+-[0-9]+$'\n'before-crash$'\n'1 ]]
    for attempt in {1..20}; do
        if [[ "$(pending_entry "$replica")" == "$before" ]]; then break; fi
        sleep 1
    done
    [[ "$(pending_entry "$replica")" == "$before" ]]
    echo "sentinel: three voters ready; replica has pending entry ${before%%$'\n'*}"
    if [[ "$failure" == sentinel-quorum ]]; then
        docker pause "${sentinels[@]:1}" >/dev/null
    fi
    started=$SECONDS
    docker kill --signal KILL "$broker" >/dev/null
    [[ "$(docker inspect -f '{{.State.Running}} {{.State.ExitCode}}' "$broker")" == "false 137" ]]
    if [[ "$failure" == sentinel-quorum ]]; then
        survivor=${sentinels[0]}
        for attempt in {1..15}; do
            flags=$(docker exec "$survivor" redis-cli -p 26379 --raw SENTINEL master saga |
                awk '$0 == "flags" {getline; print}')
            if [[ ",$flags," == *,s_down,* ]]; then break; fi
            sleep 1
        done
        [[ ",$flags," == *,s_down,* ]]
        for observation in {1..6}; do
            docker exec "$survivor" redis-cli -p 26379 SENTINEL CKQUORUM saga | grep -q 'NOQUORUM'
            address=$(docker exec "$survivor" redis-cli -p 26379 --raw SENTINEL get-master-addr-by-name saga)
            [[ "$address" == "$primary_ip"$'\n'6379 ]]
            [[ "$(docker exec "$replica" redis-cli --raw ROLE | sed -n '1p')" == slave ]]
            sleep 1
        done
        echo "sentinel: six observations after subjective down; no quorum, no promotion"
        started=$SECONDS
        docker unpause "${sentinels[@]:1}" >/dev/null
    fi
    for attempt in {1..75}; do
        agreed=0
        for sentinel in "${sentinels[@]}"; do
            address=$(docker exec "$sentinel" redis-cli -p 26379 --raw SENTINEL get-master-addr-by-name saga)
            if [[ "$address" == "$replica_ip"$'\n'6379 ]]; then
                agreed=$((agreed + 1))
            fi
        done
        if [[ "$agreed" == 3 ]]; then break; fi
        sleep 1
    done
    [[ "$agreed" == 3 ]]
    [[ "$(docker exec "$replica" redis-cli --raw ROLE | sed -n '1p')" == master ]]
    [[ "$(pending_entry "$replica")" == "$before" ]]
    endpoint=$(docker port "$replica" 6379/tcp)
    port=${endpoint##*:}
    echo "sentinel: replica promoted automatically; all three agree after $((SECONDS - started))s"
    wait_for_guest_broker "$stock"
    wait_for_guest_broker "$order"
    worker "$stock" "$stock_dir" verify-primary
    worker "$order" "$order_dir" verify-primary
else
    limactl stop "$stock"
    limactl start --tty=false "$stock"
    if [[ "$(limactl shell "$stock" -- cat /proc/sys/kernel/random/boot_id)" == "$stock_boot" ]]; then
        echo "Expected Stock to boot a new kernel" >&2
        exit 1
    fi
    echo "stock: guest reboot verified"
fi
worker "$stock" "$stock_dir" reclaim
worker "$order" "$order_dir" finish
