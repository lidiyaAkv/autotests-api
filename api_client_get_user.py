from clients.private_http_builder import AuthenticationUserDict
from clients.users.private_users_client import get_private_users_client
from clients.users.public_users_client import get_public_users_client, CreateUserRequestDict
from tools.fakers import get_random_email

# создаем пользователя create user
public_users_client = get_public_users_client()

create_users_request = CreateUserRequestDict(
    email=get_random_email(),
    password='string',
    lastName='string',
    firstName='string',
    middleName='string'
)
create_user_response = public_users_client.create_user_api(create_users_request)
create_user_response_data = create_user_response.json()
print('Create user data: ', create_user_response_data)

# получаем httpx.Client для авторизованного пользователя
# фактически авторизуемся с данными созданного пользователя
authentication_user = AuthenticationUserDict(
    email=create_users_request['email'],
    password=create_users_request['password'],
)
private_users_client = get_private_users_client(authentication_user)

# запрашиваем данные для этого пользователя get user по id
get_user_response = private_users_client.get_user_api(create_user_response_data['user']['id'])
get_user_response_data = get_user_response.json()
print('Get user data: ', get_user_response_data)

# запрашиваем данные для своего пользователя get me
get_me_response = private_users_client.get_me_api()
get_me_response_data = get_me_response.json()
print('Get me data: ', get_me_response_data)