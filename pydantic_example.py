from typing import TypedDict

from pydantic import BaseModel, Field


class UserDict(TypedDict):
    id: int
    name: str
    email: str
    #is_active: bool = True

user = UserDict(id='uyu', name='Ilon', email='mask@example.com')
print(user)

class Address(BaseModel):
    city: str = 'Nocity'
    index: int = 0

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    address: Address = Address()


user = User(id='12', name='Ilon', email='mask@example.com')
print(user)

userMoscow = User(
    id='12',
    name='Ilon',
    email='mask@example.com',
    address={'city': 'Moscow', 'index': 121111} # передаем как словарь
)

userSPB = User(
    id='12',
    name='Ilon',
    email='mask@example.com',
    address=Address(city='Moscow', index=333433) # передаем как модель
)
print(userMoscow, type(userMoscow))
print(userSPB, type(userSPB))

print(userMoscow.model_dump()) # из модели в словарь
print(userMoscow.model_dump_json()) # из модели в json

# объявили класс
class Client(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = Field(alias='isActive') # использование алиаса

# создали словарь
client_data = {
    'id': 35,
    'name': 'Ilon',
    'email': 'mask@example.com',
    'isActive': False # алиас распознан
}
print(client_data, type(client_data))

client_data_model = Client(**client_data) # распаковка словаря в модель
print(client_data_model, type(client_data_model))

client_data_dict = client_data_model.model_dump() # преобразование в словарь
print(client_data_dict, type(client_data_dict))