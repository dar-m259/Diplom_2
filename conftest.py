import pytest

from helpers import generate_random, login_data, cleanup_user_data
from api_methods.user_methods import UserMethods

@pytest.fixture
def user_data():
    user_data = {
        "email": f"{generate_random()}@example.ru",
        "password": f"{generate_random()}",
        "name": f"{generate_random()}"
        }
    
    return user_data

@pytest.fixture
def created_user_data(user_data):
    UserMethods.register_user(user_data)

    return user_data

@pytest.fixture
def user_data_and_cleanup(user_data):
    yield user_data

    cleanup_user_data(user_data)

@pytest.fixture
def created_user_data_and_cleanup(user_data):
    UserMethods.register_user(user_data)
    
    yield user_data

    cleanup_user_data(user_data)

@pytest.fixture
def logged_in_user_token(created_user_data):
    r = UserMethods.login_user(login_data(created_user_data))
    auth_token = r.json()['accessToken']
    
    yield auth_token

    UserMethods.delete_user(auth_token)
