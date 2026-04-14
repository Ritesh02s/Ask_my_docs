from app.services.query_service import QueryService


def test_procedural_query_returns_followup_instruction():
    service = QueryService(data_path="data/raw")

    response = service.query("what should i do after configuring my api")

    assert "Restart the service after configuration" in response["answer"]
    assert len(response["citations"]) >= 1