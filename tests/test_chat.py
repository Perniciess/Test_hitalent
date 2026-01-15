from fastapi.testclient import TestClient


def test_create_chat(client: TestClient):
    response = client.post("/chats/", json={"title": "test_name_chat"})
    data = response.json()

    assert response.status_code == 200
    assert data["id"] is not None
    assert data["title"] == "test_name_chat"
    assert data["created_at"] is not None


def test_zero_title(client: TestClient):
    response = client.post("/chats/", json={"title": ""})
    assert response.status_code == 422


def test_send_message(client: TestClient):
    chat_resp = client.post("/chats/", json={"title": "chat_for_message"})
    assert chat_resp.status_code == 200
    chat_id = chat_resp.json()["id"]

    response = client.post(
        f"/chats/{chat_id}/messages",
        json={"text": "test_send_message"},
    )
    data = response.json()

    assert response.status_code == 200
    assert data["id"] is not None
    assert data["text"] == "test_send_message"
    assert data["created_at"] is not None


def test_send_msg_not_existing(client: TestClient):
    response = client.post(
        "/chats/0/messages",
        json={"text": "test_send_msg_not_existing"},
    )

    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Несуществующий чат"
