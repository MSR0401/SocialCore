from app import schemas
from jose import jwt
from app.config import settings
import pytest

def test_create_user(client):  # noqa: F811
    res = client.post("/users/", json ={"email": "test3@gmail.com", "password": "test_password"})
    print(res.json())
    # pydantic model can help us validate the response is correct or not
    new_user = schemas.UserResponse(**res.json())  # noqa: F841
    assert new_user.email == "test3@gmail.com"
    assert new_user.id == 1
    assert res.status_code == 201




def test_login_user(client, test_user):
    res = client.post("/login", data={"username": test_user["email"], "password": test_user["password"]})
    # validate using pydantic token
    login_res = schemas.Token(**res.json())
    payload = jwt.decode(login_res.access_token, settings.secret_key, algorithms=[settings.algorithm])
    id = payload.get("user_id")
    assert id == test_user["id"]
    assert login_res.token_type == "bearer"
    assert res.status_code == 200


def test_incorrect_password_login(client, test_user):
    res = client.post("/login", data = {"username": test_user["email"], "password": "wrong_password"})
    print(res.json())
    assert res.json()["detail"] == "Invalid Credentials"
    assert res.status_code == 403

def test_incorrect_email_login(client, test_user):
    res = client.post("/login", data = {"username": "wrong_email@gmail.com", "password": test_user["password"]})
    print(res.json())
    assert res.json()["detail"] == "Invalid Credentials"
    assert res.status_code == 403