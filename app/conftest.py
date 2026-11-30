import os


os.environ['DATABASE_URL'] = "sqlite://"
os.environ['SECRET_KEY'] =  '93f1e117e870f987ec039e8a93d274eebdfeb5aa304e9edbba5c698a1230334a'


import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session , sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from app.database import Base , get_db
from app.models.models import User
from .main import app

@pytest.fixture(scope='session')
def test_engine():
    engine = create_engine(
        os.environ['DATABASE_URL'], connect_args ={'check_same_thread':False, 'autocommit': False}, poolclass=StaticPool)
    return engine


@pytest.fixture(scope='session')
def setup_database(test_engine):
    Base.metadata.create_all(test_engine)
    
    yield

    Base.metadata.drop_all(test_engine)
    
    test_engine.dispose()


@pytest.fixture
def db_session(test_engine, setup_database):
    conn = test_engine.connect()
    trans = conn.begin()

    test_session = Session(
        bind=conn,
        join_transaction_mode = 'create_savepoint',
    )

    session = test_session
    yield session
    
    session.close()
    trans.rollback()
    conn.close()
           



@pytest.fixture(name='client')
def client(db_session: Session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db


    client = TestClient(app)
    yield client


    app.dependency_overrides.clear()


def create_test_user(
        client: client,
        
):
    response = client.post('/user/register', json={'username': 'test100',
        'gmail': 'test100@example.com',
        'password': 'testpassword100',})
    
    assert response.status_code == 200, f'failed to create user: {response.text, }'
    return response.json()
    


def login_user(
        client: client,
        username: str = 'test100',
        password: str = 'testpassword100'
) -> str:
    response =  client.post('/user/login', data={
        'username': username,
        'password': password,
    })
    
    assert response.status_code == 200, f'failed to login user: {response.text}'
    return response.json()['access_token']


def auth_header(token: str):
    return {'Authorization': f'Bearer {token}'}