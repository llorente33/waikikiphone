from fastapi.testclient import TestClient
from waikikiphone.main import app

client_app = TestClient(app)

def test_homepage():
    response = client_app.get("/")
    assert response.status_code == 200
    assert {"message": "Welcome to WaikikiPhone"}

def test_get_all_products():
    response = client_app.get("/products")
    assert response.status_code == 200

    body = response.json()
    assert isinstance(body, list)
    assert len(body) == 4

def test_get_existing_product():
    response = client_app.get("/products/1")
    assert response.status_code == 200

    body = response.json()
    assert isinstance(body, dict)
    assert body["name"] == "WaikikiPhone Duo"

def test_get_unexisting_product():
    response = client_app.get("/products/9")
    assert response.status_code == 404
    assert {"message": "Product not found"}

def test_create_product():
    response = client_app.post("/products", json={"id": 5, "name": "WaikikiPhone 17e", "description": "Built to last", "price": 699, "quantity": 300})
    assert response.status_code == 201
    assert {"messsage": "Product successfully created"}

def test_update_existing_product():
    response = client_app.put("/products/3", json={"id": 3, "name": "WaikikiPhone Air", "description":"Light as a feather", "price":999, "quantity": 500})
    assert response.status_code == 200
    assert {"message": "Product 3 successfully updated"}

def test_update_unexisting_product():
    response = client_app.put("/products/17", json={"id": 17, "name": "WaikikiPhone 17e", "description": "Built to last", "price": 699, "quantity": 300})
    assert response.status_code == 404
    assert {"message": "Product not found"}

def test_delete_existing_product():
    response = client_app.delete("/products/4")
    assert response.status_code == 200
    assert {"message": "Product 4 successfully removed"}

def test_delete_unexisting_product():
    response = client_app.delete("/products/100")
    assert response.status_code == 404
    assert {"message": "Product not found"}