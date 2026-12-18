import httpx
from tools.fakers import get_random_email

create_user_payload = {
    "email": get_random_email(),
    "password": "string",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}

create_user_request = httpx.post('http://127.0.0.1:8000/api/v1/users', json=create_user_payload)
create_user_data = create_user_request.json()
print("Created user data: ", create_user_data)

login_payload = {
    "email": create_user_payload["email"],
    "password": create_user_payload["password"]
}

login_request = httpx.post('http://127.0.0.1:8000/api/v1/authentication/login', json=login_payload)
login_data = login_request.json()
print("Login data: ", login_data)

update_user_payload = {
    "email": get_random_email(),
    "password": "string1",
    "lastName": "string2",
    "firstName": "string3",
    "middleName": "string4"
}

headers = {"Authorization": f"Bearer {login_data["token"]["accessToken"]}"}

update_user_response = httpx.patch(
    f'http://127.0.0.1:8000/api/v1/users/{create_user_data["user"]["id"]}',
    headers=headers,
    json=update_user_payload)

update_user_data = update_user_response.json()
print("Updated user data:", update_user_data)

