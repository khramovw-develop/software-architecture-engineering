#!/bin/bash
set -euo pipefail

examples=$(cd "$(dirname "$0")/../.." && pwd)
lab="framework-node-$$"
image="${FRAMEWORK_PYTHON_IMAGE:-python:3.14-slim}"
SAGA_LAB_STOCK_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(32))')
export SAGA_LAB_STOCK_TOKEN
tls_dir=""
cleanup() {
    for role in order stock provider; do
        docker rm -f "$lab-$role" >/dev/null 2>&1 || true
        docker volume rm "$lab-$role" >/dev/null 2>&1 || true
    done
    docker network rm "$lab" >/dev/null 2>&1 || true
    if [[ -n "$tls_dir" ]]; then rm -rf -- "$tls_dir"; fi
}
docker network create --internal "$lab" >/dev/null
trap cleanup EXIT
mkdir -p "$examples/../.tmp"
tls_dir=$(mktemp -d "$examples/../.tmp/saga-tls-XXXXXX")
cat > "$tls_dir/server.ext" <<'CONFIG'
basicConstraints=critical,CA:FALSE
keyUsage=critical,digitalSignature,keyEncipherment
extendedKeyUsage=serverAuth
subjectAltName=DNS:stock
CONFIG
issue_cert() {
    local version=$1
    openssl req -x509 -newkey rsa:2048 -nodes -days 1 -subj "/CN=SagaLabCA-$version" \
        -addext basicConstraints=critical,CA:TRUE -addext keyUsage=critical,keyCertSign \
        -keyout "$tls_dir/ca-$version.key" -out "$tls_dir/ca-$version.pem" >/dev/null 2>&1
    openssl req -new -newkey rsa:2048 -nodes -subj /CN=stock \
        -keyout "$tls_dir/stock-$version.key" -out "$tls_dir/stock-$version.csr" >/dev/null 2>&1
    openssl x509 -req -in "$tls_dir/stock-$version.csr" -CA "$tls_dir/ca-$version.pem" \
        -CAkey "$tls_dir/ca-$version.key" -CAcreateserial -days 1 -extfile "$tls_dir/server.ext" \
        -out "$tls_dir/stock-$version.pem" >/dev/null
}
issue_cert initial
issue_cert rotated
cat "$tls_dir/ca-initial.pem" "$tls_dir/ca-rotated.pem" > "$tls_dir/ca-overlap.pem"

start_node() {
    local role=$1 version=${2:-initial}
    local env_options=()
    if [[ "$role" == stock ]]; then
        env_options=(-e SAGA_LAB_STOCK_TOKEN --network-alias stock-invalid
            --mount "type=bind,src=$tls_dir/stock-$version.key,dst=/stock.key,readonly"
            --mount "type=bind,src=$tls_dir/stock-$version.pem,dst=/stock.pem,readonly")
    fi
    docker run -d ${env_options[@]+"${env_options[@]}"} --name "$lab-$role" --network "$lab" --network-alias "$role" \
        --mount "type=bind,src=$examples,dst=/examples,readonly" \
        --mount "type=volume,src=$lab-$role,dst=/state" "$image" \
        python /examples/distributed-system/node-lab/node.py "$role" >/dev/null
}
for role in order stock provider; do
    docker volume create "$lab-$role" >/dev/null
    start_node "$role"
done

current_ca=initial
retired_token=""
client() {
    docker run --rm -i --network "$lab" -e "PHASE=$1" -e SAGA_LAB_STOCK_TOKEN \
        -e "SAGA_LAB_RETIRED_TOKEN=$retired_token" \
        --mount "type=bind,src=$tls_dir/ca-${2:-$current_ca}.pem,dst=/saga-ca.pem,readonly" \
        --mount "type=bind,src=$examples,dst=/examples,readonly" "$image" \
        python /examples/distributed-system/node-lab/verify.py
}

client establish
docker network disconnect "$lab" "$lab-stock"
client unavailable
docker network connect --alias stock --alias stock-invalid "$lab" "$lab-stock"
docker restart "$lab-order" >/dev/null
policy_table() {
    docker exec "$lab-stock" python -c '
import sqlite3
import sys

with sqlite3.connect("/state/node.db") as db:
    db.execute(sys.argv[1])
' "$1"
}
policy_table 'ALTER TABLE release_grants RENAME TO paused_release_grants'
client policy_unavailable
policy_table 'ALTER TABLE paused_release_grants RENAME TO release_grants'
client trust_overlap overlap
docker rm -f "$lab-stock" >/dev/null
start_node stock rotated
client trust_overlap overlap
client trust_rotated rotated
client trust_rejected initial
current_ca=rotated

retired_token=$SAGA_LAB_STOCK_TOKEN
SAGA_LAB_STOCK_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(32))')
docker rm -f "$lab-stock" >/dev/null
start_node stock rotated
client credential_rotated
retired_token=""
client recover
policy_table "DELETE FROM release_grants WHERE controller='order-controller' AND order_id='order-1'"
client revoked
