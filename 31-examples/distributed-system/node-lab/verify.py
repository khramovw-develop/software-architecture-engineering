"""Drive the private nodes via HTTP from a separate client container."""

import http.client
import json
import os
import ssl
import sys
import time

sys.path.insert(0, "/examples/integration-heavy")
from delivery_policy import NextStep, Outcome, next_step


AUTHORIZATION = f"Bearer {os.environ['SAGA_LAB_STOCK_TOKEN']}"
RESERVATIONS = ["order-1", "order-2"]
STOCK_TLS = ssl.create_default_context(cafile="/saga-ca.pem")


def request(node, path, *, authorization=None, **data):
    if node == "stock":
        connection = http.client.HTTPSConnection(node, 8080, timeout=2, context=STOCK_TLS)
    else:
        connection = http.client.HTTPConnection(node, 8080, timeout=2)
    try:
        connection.request("POST", path, json.dumps(data),
                           {"Authorization": authorization} if authorization is not None else {})
        response = connection.getresponse()
        if response.status == 401:
            assert response.getheader("WWW-Authenticate") == "Bearer"
        return response.status, json.load(response)
    finally:
        connection.close()


def ready(node):
    for _ in range(40):
        try:
            if request(node, "/state")[0] == 200:
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"{node} unavailable")


def verify_stock_tls():
    for host, context, expected in (
        ("stock", ssl.create_default_context(), "unable to get local issuer certificate"),
        ("stock-invalid", STOCK_TLS, "hostname mismatch"),
    ):
        connection = http.client.HTTPSConnection(host, 8080, timeout=2, context=context)
        try:
            connection.connect()
        except ssl.SSLCertVerificationError as error:
            assert expected in error.verify_message.lower(), error
        else:
            raise AssertionError(f"Unexpectedly trusted TLS endpoint {host}")
        finally:
            connection.close()

    connection = http.client.HTTPConnection("stock", 8080, timeout=2)
    try:
        connection.request("POST", "/state", "{}")
        connection.getresponse()
    except (http.client.RemoteDisconnected, ConnectionResetError):
        pass
    else:
        raise AssertionError("Stock accepted plaintext HTTP")
    finally:
        connection.close()
    print("tls: rejects untrusted issuer, wrong hostname and plaintext")


phase = os.environ["PHASE"]
ready("order")
if phase == "establish":
    ready("provider")
    ready("stock")
    verify_stock_tls()
    assert request("stock", "/state")[1]["effects"] == RESERVATIONS
    assert request("provider", "/notify", id="notify-1")[0] == 503
    assert next_step(Outcome.UNCERTAIN, can_retry=True, provider_honors_key=True) is NextStep.RETRY
    assert request("provider", "/notify", id="notify-1")[0] == 200
    assert request("provider", "/state")[1]["effects"] == ["notify-1"]
    assert request("order", "/event", event="stock_reserved")[1]["phase"] == "WAITING_FOR_DELIVERY"
    event = request("order", "/event", event="delivery_unavailable", ack="reserve_delivery")
    assert event[1]["phase"] == "RELEASING_STOCK"
    print("provider_retry: one effect; saga: compensation persisted")
elif phase == "unavailable":
    try:
        request("stock", "/release", id="order-1", step_id="order-1:release-stock", authorization=AUTHORIZATION)
    except OSError:
        pass
    else:
        raise AssertionError("Detached stock unexpectedly reachable")
    assert request("order", "/state")[1] == {"phase": "RELEASING_STOCK", "pending": ["release_stock"]}
    print("network_unavailable: compensation still pending")
elif phase == "policy_unavailable":
    ready("stock")
    assert request("stock", "/release", id="order-1", step_id="order-1:release-stock", authorization=AUTHORIZATION)[0] == 503
    assert request("stock", "/state")[1]["effects"] == RESERVATIONS
    print("policy_unavailable: 503; both reservations intact")
elif phase in ("trust_overlap", "trust_rotated"):
    ready("stock")
    assert request("stock", "/state")[1]["effects"] == RESERVATIONS
    print(f"{phase}: HTTPS accepted and both reservations intact")
elif phase == "trust_rejected":
    connection = http.client.HTTPSConnection("stock", 8080, timeout=2, context=STOCK_TLS)
    try:
        connection.connect()
    except ssl.SSLCertVerificationError as error:
        assert "unable to get local issuer certificate" in error.verify_message.lower(), error
    else:
        raise AssertionError("Retired trust bundle accepted new certificate")
    finally:
        connection.close()
    print("trust_rejected: old-only CA bundle rejects rotated certificate")
elif phase == "credential_rotated":
    ready("stock")
    retired = f"Bearer {os.environ['SAGA_LAB_RETIRED_TOKEN']}"
    assert request("stock", "/release", id="order-1", step_id="order-1:release-stock",
                   authorization=retired)[0] == 401
    assert request("stock", "/release", id="order-2", step_id="order-2:release-stock",
                   authorization=AUTHORIZATION)[0] == 403
    assert request("stock", "/state")[1]["effects"] == RESERVATIONS
    print("credential_rotated: old bearer denied; new bearer still subject to order grant")
elif phase == "recover":
    ready("stock")
    assert request("order", "/state")[1] == {"phase": "RELEASING_STOCK", "pending": ["release_stock"]}
    assert request("stock", "/state")[1]["effects"] == RESERVATIONS
    assert request("stock", "/release", id="order-1")[0] == 401
    assert request("stock", "/release", id="order-1", authorization="Bearer invalid")[0] == 401
    assert request("stock", "/release", id="order-2", authorization=AUTHORIZATION)[0] == 403
    assert request("stock", "/release", id="order-1", authorization=AUTHORIZATION)[0] == 400
    assert request("stock", "/release", id="order-1", step_id="order-2:release-stock",
                   authorization=AUTHORIZATION)[0] == 400
    assert request("stock", "/state")[1]["effects"] == RESERVATIONS
    print("correlation: missing or mismatched step ID rejected; both reservations intact")
    print("authorization: missing or invalid credential denied; foreign order denied; both reservations intact")
    for _ in range(2):
        assert request("stock", "/release", id="order-1", step_id="order-1:release-stock", authorization=AUTHORIZATION)[0] == 200
    assert request("order", "/event", event="stock_released", ack="release_stock")[1]["phase"] == "CANCELLED"
    assert request("order", "/state")[1] == {"phase": "CANCELLED", "pending": []}
    assert request("stock", "/state")[1]["effects"] == ["order-2"]
    print("restart_and_replay: cancelled, only unrelated reservation remains, empty outbox")
elif phase == "revoked":
    ready("stock")
    status, _ = request("stock", "/release", id="order-1", step_id="order-1:release-stock",
                        authorization=AUTHORIZATION)
    assert status == 403
    assert request("order", "/state")[1] == {"phase": "CANCELLED", "pending": []}
    assert request("stock", "/state")[1]["effects"] == ["order-2"]
    print("revoked: repeat denied after grant removal; terminal state and unrelated reservation intact")
else:
    raise ValueError(phase)
