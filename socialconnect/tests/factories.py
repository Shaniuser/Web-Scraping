import pytest
from factory import Faker, Sequence
from factory.alchemy import SQLAlchemyAsyncSession


class UserFactory(SQLAlchemyAsyncSession):
    class Meta:
        model = "app.models.user.User"
        sqlalchemy_session = None  # Will be set in conftest
    
    email = Faker("email")
    username = Sequence(lambda n: f"user{n}")
    hashed_password = "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW"  # "password"
