import pytest
from app.main import app  

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_shorten_valid_url(client):
    response = client.post('/api/shorten', json={'url': 'https://example.com'})
    assert response.status_code == 200
    data = response.get_json()
    assert 'short_code' in data
    assert data['short_code']

def test_shorten_invalid_url(client):
    response = client.post('/api/shorten', json={'url': 'invalid-url'})
    assert response.status_code == 400
    data = response.get_json()
    assert data['error'] == 'Invalid URL'

def test_redirect_short_code(client):
    # First, shorten the URL
    shorten_response = client.post('/api/shorten', json={'url': 'https://example.com'})
    short_code = shorten_response.get_json()['short_code']

    # Then, test redirection
    redirect_response = client.get(f'/{short_code}', follow_redirects=False)
    assert redirect_response.status_code == 302
    assert redirect_response.headers['Location'] == 'https://example.com'
