import pytest
from app import app 

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):   # <-- Hàm phải bắt đầu bằng "test_"
    """Kiểm tra endpoint /health trả về 200 OK"""
    rv = client.get('/health')
    assert rv.status_code == 200