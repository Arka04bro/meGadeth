def test_beginner_page_loads(client):
    response = client.get("/beginner")
    assert response.status_code == 200
    assert "What is this?" in response.text


def test_beginner_upload(client, sample_image):
    with open(sample_image, "rb") as f:
        response = client.post(
            "/beginner",
            files={"image": ("test.jpg", f, "image/jpeg")},
        )
    assert response.status_code == 200
    # Should have educational content, not raw scores
    assert "What is it?" in response.text or "What should I do?" in response.text
    assert "Try Another Photo" in response.text
