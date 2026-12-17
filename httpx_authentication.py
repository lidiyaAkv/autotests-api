import httpx

login_payload = {
    "email": "some@email.com",
    "password": "some"
}

login_response = httpx.post('http://127.0.0.1:8000/api/v1/authentication/login', json=login_payload)
login_response_data = login_response.json()
print("Login response json: ", login_response_data)
print("Status code: ", login_response.status_code)

#refreshToken = login_response.json().get('token').get('refreshToken')

refresh_payload = {
    "refreshToken": login_response.json()['token']['refreshToken']
}

refresh_response = httpx.post('http://127.0.0.1:8000/api/v1/authentication/refresh', json=refresh_payload)
refresh_response_data = refresh_response.json()
print("Login response json: ", refresh_response_data)
print("Status code: ", refresh_response.status_code)
