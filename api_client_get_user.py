from clients.private_http_builder import AuthenticationUserSchema
from clients.users.private_users_client import get_private_users_client
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema
from tools.fakers import get_random_email

# получаем httpx.Client для неавторизованного пользователя
public_users_client = get_public_users_client()

# создаем пользователя create user
create_users_request = CreateUserRequestSchema(
    email=get_random_email(),
    password='string',
    last_name='string',
    first_name='string',
    middle_name='string'
)
create_user_response = public_users_client.create_user(create_users_request)
print('Create user data: ', create_user_response)

# получаем httpx.Client для авторизованного пользователя
# фактически авторизуемся с данными созданного пользователя
authentication_user = AuthenticationUserSchema(
    email=create_users_request.email,
    password=create_users_request.password,
)
private_users_client = get_private_users_client(authentication_user)

# запрашиваем данные для этого пользователя get user по id
get_user_response = private_users_client.get_user(create_user_response.user.id)
print('Get user data: ', get_user_response)

# запрашиваем данные для своего пользователя get me
get_me_response = private_users_client.get_me_api()
get_me_response_data = get_me_response.json()
print('Get me data: ', get_me_response_data)