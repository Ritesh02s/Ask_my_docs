from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_query_endpoint_returns_answer():
    response = client.post(
        "/query",
        json={"query": "what should i do after configuring my api"}
    )

    assert response.status_code == 200

    data = response.json()

    assert "answer" in data
    assert "citations" in data
    assert isinstance(data["citations"], list)