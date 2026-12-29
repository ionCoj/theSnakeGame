import pytest
from app import create_app

@pytest.fixture
def app():
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'SECRET_KEY': 'test_secret_key',
        'WTF_CSRF_ENABLED': False,
        'MIN_SECONDS_BETWEEN_POINTS' : 0
    })
    return app

@pytest.fixture
def client(app):
    return app.test_client()
