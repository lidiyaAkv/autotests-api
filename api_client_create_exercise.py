from clients.courses.courses_client import get_courses_client
from clients.courses.courses_schema import CreateCourseRequestSchema
from clients.exercises.exercises_client import get_exercises_client
from clients.exercises.exercises_schema import CreateExerciseRequestSchema
from clients.files.files_client import get_files_client
from clients.files.files_schema import CreateFileRequestSchema
from clients.private_http_builder import AuthenticationUserSchema
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema
from tools.fakers import get_random_email

public_users_client = get_public_users_client()

create_users_request = CreateUserRequestSchema(
    email=get_random_email(),
    password='string',
    last_name='Surname',
    first_name='Name',
    middle_name='Mc'
)
create_user_response = public_users_client.create_user(create_users_request)

authentication_user = AuthenticationUserSchema(
    email=create_users_request.email,
    password=create_users_request.password
)

files_client = get_files_client(authentication_user)
courses_client = get_courses_client(authentication_user)
exercises_client = get_exercises_client(authentication_user)

create_file_request = CreateFileRequestSchema(
    filename='image.png',
    directory='courses',
    upload_file='./testdata/files/image.png'
)
create_file_response = files_client.create_file(create_file_request)
print('Create file data:', create_file_response)

create_course_request = CreateCourseRequestSchema(
    title='Pytest',
    maxScore=200,
    minScore=10,
    description='This is a test course',
    estimatedTime='3 weeks',
    previewFileId=create_file_response.file.id,
    createdByUserId=create_user_response.user.id,
)
create_course_response = courses_client.create_course(create_course_request)
print('Create course data:', create_course_response)

create_exercise_request = CreateExerciseRequestSchema(
    title='Fixtures',
    courseId=create_course_response.course.id,
    maxScore=15,
    minScore=5,
    orderIndex=3,
    description='Practice writing fixtures',
    estimatedTime='1 day'
)
create_exercise_response = exercises_client.create_exercise(create_exercise_request)
print('Create exercise data:', create_exercise_response)
