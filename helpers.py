from faker import Faker
from api_methods.user_methods import UserMethods

faker = Faker()

def generate_random():
    return faker.password(length=10, special_chars=False, digits=True, upper_case=False, lower_case=True)

def login_data(user_data):
    return {
        "email": user_data["email"],
        "password": user_data["password"]
        }

def empty_field(user_data, field):
    user_data[field] = ''

    return user_data

def wrong_field(user_data, field):
    user_data[field] = generate_random()
    
    return user_data

def cleanup_user_data(user_data):
    r = UserMethods.login_user(login_data(user_data))
    auth_token = r.json()['accessToken']
    UserMethods.delete_user(auth_token)

def optional_cleanup_not_logged_in(r, user_data):
    if r.status_code == 200:
        cleanup_user_data(login_data(user_data))

def optional_cleanup_logged_in(r):
    if r.status_code == 200:
        auth_token = r.json()['accessToken']
        UserMethods.delete_user(auth_token)
