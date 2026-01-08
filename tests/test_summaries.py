async def mock_summarize_text(text: str) -> str:
    return "Mocked summary."

def test_create_summary(client, monkeypatch):
    monkeypatch.setattr(
        "api.summaries.summarize_text",
        mock_summarize_text,
    )

    response = client.post(
        "/summaries/",
        json={"text": "This is a long piece of text that needs summarizing."}
    )

    assert response.status_code == 201
    assert response.json()["summary"] == "Mocked summary."
