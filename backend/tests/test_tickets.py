def make_ticket(client, **overrides):
    payload = {
        "title": "Impressora não funciona",
        "description": "A impressora do 2º andar não imprime desde ontem.",
        "requester_email": "maria@empresa.com",
        **overrides,
    }
    return client.post("/tickets", json=payload)


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_ticket(client):
    response = make_ticket(client, priority="high")
    assert response.status_code == 201
    body = response.json()
    assert body["id"] > 0
    assert body["status"] == "open"
    assert body["priority"] == "high"


def test_create_ticket_invalid_email(client):
    response = make_ticket(client, requester_email="email-invalido")
    assert response.status_code == 422


def test_list_and_filter_by_status(client):
    first = make_ticket(client).json()
    make_ticket(client, title="Sem acesso à VPN")
    client.patch(f"/tickets/{first['id']}", json={"status": "resolved"})

    assert len(client.get("/tickets").json()) == 2
    resolved = client.get("/tickets", params={"status": "resolved"}).json()
    assert [t["id"] for t in resolved] == [first["id"]]


def test_update_ticket(client):
    ticket = make_ticket(client).json()
    response = client.patch(
        f"/tickets/{ticket['id']}", json={"status": "in_progress", "priority": "critical"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"
    assert response.json()["priority"] == "critical"


def test_delete_ticket(client):
    ticket = make_ticket(client).json()
    assert client.delete(f"/tickets/{ticket['id']}").status_code == 204
    assert client.get(f"/tickets/{ticket['id']}").status_code == 404


def test_get_missing_ticket(client):
    assert client.get("/tickets/999").status_code == 404
