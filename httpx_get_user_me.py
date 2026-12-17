import httpx

login_payload = {
    "email": "some@email.com",
    "password": "some"
}
login_response = httpx.post('http://127.0.0.1:8000/api/v1/authentication/login', json=login_payload)

access_token = login_response.json()['token']['accessToken']

headers = {"Authorization": f"Bearer {access_token}"}
me_response = httpx.get('http://127.0.0.1:8000/api/v1/users/me', headers=headers)
me_response_data = me_response.json()

print("User data: ", me_response_data)
print("Status code: ", me_response.status_code)
