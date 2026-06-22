from app.database import get_db, Base
from app.main import app
from fastapi.testclient import TestClient  # Allows us to send fake HTTP requests to our API
from app.config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import pytest
from app.oauth2 import create_access_token
from app import models

# use a test database
SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}_test'

#create connection to test database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# create the testing session maker
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture()
def session():
    # drop and create tables from the SQLAlchemy models
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture()
def client(session):
    def override_get_db():
        try:
            yield session
        finally:
            session.close()

    #swap the get_db dependencies with override_get_db
    app.dependency_overrides[get_db] = override_get_db  
    yield TestClient(app)

@pytest.fixture
def test_user(client):
    user_data = {"email": "jay@gmail.com", "password": "password123"}
    res = client.post("/users/", json=user_data)
    print(res.json())
    new_user = res.json()
    new_user["password"] = user_data["password"]
    assert res.status_code == 201
    return new_user

@pytest.fixture
def test_user2(client):
    user_data = {"email": "mahipal@gmail.com", "password": "password456"}
    res = client.post("/users/", json=user_data)
    print(res.json())
    new_user = res.json()
    new_user["password"] = user_data["password"]
    assert res.status_code == 201
    return new_user

@pytest.fixture
def token(test_user):
    return create_access_token({"user_id": test_user["id"]})

@pytest.fixture
def authorized_client(client, token):
    # adding the token to the client
    client.headers = {
        **client.headers,
        "Authorization": f"Bearer {token}"
    }
    return client

# create posts for the test database
@pytest.fixture
def test_posts(test_user, test_user2, session):
    posts = [{"title": "first title",
              "content": "first content",
              "owner_id": test_user["id"]
              },
              {"title": "second title",
              "content": "second content",
              "owner_id": test_user["id"]
              },
              {"title": "second title",
                "content": "second content",
                "owner_id": test_user["id"]
               },
               {"title": "user2 post title",
                "content": "user2 post content",
                "owner_id": test_user2["id"]
                }
            ]
    def create_post_model(post):
        return models.Post(**post)
    
    post_map = map(create_post_model, posts)

    posts_list = list(post_map)

    session.add_all(posts_list)
    session.commit()

    return session.query(models.Post).all()