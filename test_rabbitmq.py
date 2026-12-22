"""Test facultatif du lab par l'API Management (Python 3, bibliothèque standard)."""
import base64
import json
import os
import urllib.error
import urllib.request

HOST = os.environ.get("RABBITMQ_URL", "http://127.0.0.1:15672").rstrip("/")
USER = os.environ.get("RABBITMQ_USER", "guest")
PASSWORD = os.environ.get("RABBITMQ_PASSWORD", "guest")
TOKEN = base64.b64encode(f"{USER}:{PASSWORD}".encode()).decode()
EXCHANGE = "/api/exchanges/%2F/2iteExchange"
QUEUE = "/api/queues/%2F/2iteQueue"
MESSAGE = "Hi I'm Oussama from RabbitMQ WebUI"


def api(method, path, data=None):
    content = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(
        HOST + path,
        data=content,
        method=method,
        headers={"Authorization": "Basic " + TOKEN, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=10) as response:
        body = response.read()
        return json.loads(body) if body else None


def main():
    api("PUT", EXCHANGE, {"type": "direct", "durable": True, "auto_delete": False, "internal": False, "arguments": {}})
    print("Exchange 2iteExchange : direct, durable")
    api("PUT", QUEUE, {"durable": True, "auto_delete": False, "arguments": {"x-queue-type": "classic"}})
    print("Queue 2iteQueue : classic, durable")
    api("POST", "/api/bindings/%2F/e/2iteExchange/q/2iteQueue", {"routing_key": "", "arguments": {}})
    print("Binding : routing key vide")
    result = api("POST", EXCHANGE + "/publish", {"properties": {}, "routing_key": "", "payload": MESSAGE, "payload_encoding": "string"})
    if not result.get("routed"):
        raise RuntimeError("Message non routé : vérifier le binding.")
    print("Publication routée :", result)
    messages = api("POST", QUEUE + "/get", {"count": 1, "ackmode": "ack_requeue_true", "encoding": "auto", "truncate": 50000})
    if not messages:
        raise RuntimeError("Aucun message lu : vérifier qu'aucun autre consommateur ne vide la queue.")
    print("Message lu (remis en file) :", messages[0]["payload"])
    if messages[0]["payload"] != MESSAGE:
        print("Attention : la file contenait déjà un autre message. Vérifier les messages dans l'interface.")


if __name__ == "__main__":
    try:
        main()
    except (urllib.error.URLError, RuntimeError) as exc:
        raise SystemExit(f"Test interrompu : {exc}") from exc
