from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_bookings():
    response = client.get("/bookings/")
    assert response.status_code == 200