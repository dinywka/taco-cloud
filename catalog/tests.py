from django.test import TestCase

def test_health_returns_ok(client):
    response = client.get("/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_ingredients_list_has_required_fields(client):
    response = client.get("/api/ingredients/")
    assert response.status_code == 200
    data =  response.json()
    assert "ingredients" in data
    assert len(data["ingredients"]) > 0
    for ingredient in data["ingredients"]:
        assert "id" in ingredient
        assert "name" in ingredient
        assert "category" in ingredient
        assert "price" in ingredient
        assert "is_available" in ingredient

