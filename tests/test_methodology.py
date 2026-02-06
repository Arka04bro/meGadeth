def test_methodology_page_loads(client):
    response = client.get("/methodology")
    assert response.status_code == 200
    assert "Archaeological Methods" in response.text


def test_methodology_has_sections(client):
    response = client.get("/methodology")
    assert "Excavation Techniques" in response.text
    assert "Documentation Protocols" in response.text
    assert "Artifact Handling" in response.text
    assert "Conservation Basics" in response.text
    assert "Legal and Ethical" in response.text
