def test_catalog_empty(client):
    response = client.get("/catalog")
    assert response.status_code == 200
    assert "Artifact Catalog" in response.text


def test_save_and_view_artifact(client):
    # Save an artifact
    response = client.post(
        "/catalog/save",
        data={
            "primary_type": "pottery",
            "confidence": "0.85",
            "confidence_level": "high",
            "all_scores_json": "[]",
            "image_path": "/uploads/test.jpg",
            "site_name": "Test Site",
            "location": "Grid A1",
            "layer_context": "Context 101",
            "notes": "Test artifact",
            "finder": "Tester",
        },
        follow_redirects=False,
    )
    assert response.status_code == 303

    # Check catalog shows the artifact
    response = client.get("/catalog")
    assert response.status_code == 200
    assert "pottery" in response.text.lower()


def test_export_csv(client):
    # Save an artifact first
    client.post(
        "/catalog/save",
        data={
            "primary_type": "stone",
            "confidence": "0.7",
            "confidence_level": "moderate",
            "all_scores_json": "[]",
            "image_path": "/uploads/test.jpg",
        },
        follow_redirects=False,
    )

    response = client.get("/catalog/export/csv")
    assert response.status_code == 200
    assert "text/csv" in response.headers.get("content-type", "")
    assert "stone" in response.text
