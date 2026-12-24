from clients.courses.courses_client import get_courses_client
from clients.courses.courses_schema import CreateCourseRequestSchema
from clients.files.files_client import get_files_client
from clients.files.files_schema import CreateFileRequestSchema
from clients.private_http_builder import AuthenticationUserSchema
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema
from tools.fakers import get_random_email

# получаем httpx.Client для неавторизованного пользователя
public_users_client = get_public_users_client()

# создаем пользователя
create_users_request = CreateUserRequestSchema(
    email=get_random_email(),
    password='string',
    last_name='string',
    first_name='string',
    middle_name='string'
)
create_user_response = public_users_client.create_user(create_users_request)

# получаем httpx.Client для авторизованного пользователя
# фактически авторизуемся с данными созданного пользователя
authentication_user = AuthenticationUserSchema(
    email=create_users_request.email,
    password=create_users_request.password,
)

# получаем httpx.Client для файлового апи с данными авторизованного пользователя
files_client = get_files_client(authentication_user)

# создаем новый файл на сервере
create_file_request = CreateFileRequestSchema(
    filename='image.png',
    directory='courses',
    upload_file='./testdata/files/image.png'
)
create_file_response = files_client.create_file(create_file_request)
print('Create file data: ', create_file_response)

# получаем httpx.Client для апи курсов с данными авторизованного пользователя
courses_client = get_courses_client(authentication_user)

# создаем новый курс с данными файла и пользователя, созданными ранее
create_course_request = CreateCourseRequestSchema(
    title='Python',
    max_score=200,
    min_score=10,
    description='Python API course',
    estimated_time='2 weeks',
    preview_file_id=create_file_response.file.id,
    created_by_user_id=create_user_response.user.id
)
create_course_response = courses_client.create_course(create_course_request)
print('Create course data:', create_course_response)
