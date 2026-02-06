def test_identify_page_loads(client):
    response = client.get("/identify")
    assert response.status_code == 200
    assert "Identify Artifact" in response.text


def test_identify_upload(client, sample_image):
    with open(sample_image, "rb") as f:
        response = client.post(
            "/identify",
            files={"image": ("test.jpg", f, "image/jpeg")},
            data={"location": "Test Grid A1", "notes": "Test note"},
        )
    assert response.status_code == 200
    assert "Classification Results" in response.text
    assert "confidence" in response.text.lower()


def test_identify_api(client, sample_image):
    with open(sample_image, "rb") as f:
        response = client.post(
            "/identify/api",
            files={"image": ("test.jpg", f, "image/jpeg")},
        )
    assert response.status_code == 200
    data = response.json()
    assert "top_category" in data
    assert "top_confidence" in data
    assert "all_scores" in data
    assert len(data["all_scores"]) == 9
