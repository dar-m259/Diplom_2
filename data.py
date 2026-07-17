data = {
    "ingredients": [
                "61c0c5a71d1f82001bdaaa6d",
                "61c0c5a71d1f82001bdaaa6f",
                "61c0c5a71d1f82001bdaaa72"
            ]
}

wrong_data = {
    "ingredients": [
                "61c0c5a71",
                "61c0c"
            ]
}

wrong_data_1 = {
    "ingredients": [
                "61c0c5a71d1f82001bdaaa6d",
                "61c0c"
            ]
}

wrong_data_2 = {
    "ingredients": [
                "61c0c5a71d1f82001bdaaa6d",
                "61c0c",
                "61c0c5a71d1f82001bdaaa72"
            ]
}

class Error:

    NO_INGREDIENTS = {"success": False, "message": "Ingredient ids must be provided"}
    UNAUTHORIZED = {"success": False, "message": "You should be authorised"}
    INCORRECT_EMAIL_PASSWORD = {"success": False, "message": "email or password are incorrect"}
    EXISTING_USER = {"success": False, "message": "User already exists"}
    REQUIRED_FIELDS = {"success": False, "message": "Email, password and name are required fields"}
