import httpx

# response = httpx.get('https://jsonplaceholder.typicode.com/todos/2')
#
# print(response.status_code)
# print(response.json(), "\n")
#
# data = {
#     "title": "New task",
#     "completed": False,
#     "userId": 1
# }
#
# response = httpx.post('https://jsonplaceholder.typicode.com/todos', json=data)
#
# print(response.status_code)
# # print(response.request.headers, "\n")
# print(response.json(), "\n")
#
# data = {"username": "testUser", "password": "12345"}
# response = httpx.post('https://httpbin.org/post', data=data)
#
# print(response.status_code)
# print(response.request.headers, "\n")
# print(response.json(), "\n")
#
# headers = {"Authorization": "Bearer my_secret_token" }
# response = httpx.get('https://httpbin.org/get', headers=headers)
#
# print(response.status_code)
# print(response.request.headers, "\n")
# print(response.json(), "\n")
#
# # response = httpx.get('https://jsonplaceholder.typicode.com/todos?userId=1')
# params = {"userId": 4}
# response = httpx.get('https://jsonplaceholder.typicode.com/todos', params=params)
#
# print(response.url)
# print(response.json(), "\n")
#
# file = {"file": ("example.txt", open("example.txt", "rb"))}
# response = httpx.post('https://httpbin.org/post', files=file)
#
# print(response.url)
# print(response.json(), "\n")
#
# with httpx.Client() as client:
#     response1 = client.get('https://jsonplaceholder.typicode.com/todos/1')
#     response2 = client.get('https://jsonplaceholder.typicode.com/todos/2')
#
# print(response1.json())
# print(response2.json(), "\n")
#
# client = httpx.Client(headers={"Authorization": "Bearer my_secret_token"})
# response = client.get('https://httpbin.org/get')
#
# print(response.json(), "\n")

try:
    response = httpx.get('https://jsonplaceholder.typicode.com/todos/invalid_link')
    response.raise_for_status()
except httpx.HTTPStatusError as e:
    print(f'Ошибка запроса: {e}')

try:
    response = httpx.get('https://httpbin.org/delay/5', timeout=2)
except httpx.ReadTimeout:
    print('Запрос превысил лимит времени')
