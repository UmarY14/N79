from json import JSONDecodeError
from models.language import Language
from utils import generate_id
from datetime import datetime
import json
from session import Session
from utils import Response
from models.user import User
session = Session()



class User:
    def __init__(self,
                 username : str,
                 password : str,
                 full_name : str | None = None,
                 contacts : list | None = None,
                 language : Language | None = None,
                 created_at : datetime | None = None,
                 ):
        self.id = generate_id()
        self.username = username
        self.password = password
        self.full_name = full_name
        self.language = language or Language.ENGLISH.value
        self.created_at = created_at or str(datetime.now())
        self.contacts = contacts or []


    def add_contact(new_contact_name : str):
     users = User.load()
     user = session.check_session()
     if user is None:
        return Response("You are not logged in",401)

     if new_contact_name not in users:
        return Response(f"This user({new_contact_name} is not found your telegram db)",401)

     if new_contact_name in users[user.username]["contacts"]:
        return Response(f"This user({new_contact_name} is already added)",401)

     if new_contact_name == user.username:
        return Response("You cannot add yourself",401)


     users[user.username]["contacts"].append(new_contact_name)
     User.save(users)
     return Response("Contact added✅✅",201)

    @staticmethod
    def load():
        try:
            with open('database/users.json', 'r') as file:
                return json.load(file)
        except JSONDecodeError as e:
            return {}

    @staticmethod
    def save(users : dict[str,dict[str,str]]):
        with open('database/users.json', 'w') as file:
            json.dump(users, file,indent = 4)

    @staticmethod
    def from_dict(user_data : dict):
        return User(
            username = user_data.get('username'),
            password = user_data.get('password'),
            full_name = user_data.get('full_name'),
            language = user_data.get('language'),
            created_at = user_data.get('created_at'),
            contacts = user_data.get('contacts'),
        )









