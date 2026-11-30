from .conftest import auth_header, create_test_user , login_user
from fastapi.testclient import TestClient
import pytest



def test_create_user_sucess(client: TestClient):
    response = client.post('user/register', 
                           json={'username': 'test_user', 'gmail': 'test@example.com', 'password': 'password123'})
    
    assert response.status_code == 200
    data = response.json()
    assert data['username'] == 'test_user'
    assert data['gmail'] == 'test@example.com'

def test_create_user_validation_error(client: TestClient):
    response = client.post('user/register', json={'username': 'test_user'})

    assert response.status_code == 422 , f'failed {response.text}'

def test_existing_email_error(client: TestClient):
    user_1 = client.post('user/register', 
                           json={'username': 'test_user', 'gmail': 'test@example.com', 'password': 'password123'})
    
    response = client.post('user/register', 
                           json={'username': 'john doe', 'gmail': 'test@example.com', 'password': '321dorwssap'})
    
    assert response.status_code == 400 
    assert response.json()['detail'] == 'Email already exist'

def test_get_user_applications_error(client: TestClient):
    user = create_test_user(client)
    token = login_user(client)
    headers = auth_header(token)

    post = client.post('/applications/',
                           json={'position':'SWE', 
                                    'industry':'Tech',
                                    'location':'TX',
                                    'date_applied':'2026-01-01',
                                    'salary': 100000,
                                    'status':'Pending',
                                    'company':'Meta',
                                   }, 
                            headers=headers)


    response = client.get('user/me/applications' )

    assert response.status_code == 401 , f'Failed {response.text}'


def test_stats(client: TestClient):

    user = create_test_user(client)
    token = login_user(client)
    headers = auth_header(token)

    post = client.post('/applications/',
                           json={'position':'SWE', 
                                    'industry':'Tech',
                                    'location':'TX',
                                    'date_applied':'2026-01-01',
                                    'salary': 100000,
                                    'status':'Pending',
                                    'company':'Meta',
                                   }, 
                            headers=headers)
    
    post = client.post('/applications/',
                           json={'position':'Ml Engineer', 
                                    'industry':'Tech',
                                    'location':'CA',
                                    'date_applied':'2026-01-02',
                                    'salary': 100000,
                                    'status':'Pending',
                                    'company':'Google',
                                   }, 
                            headers=headers)
    
    post = client.post('/applications/',
                           json={'position':'Police Officer', 
                                    'industry':'Security',
                                    'location':'TX',
                                    'date_applied':'2026-01-01',
                                    'salary': 90000,
                                    'status':'Ghosted',
                                    'company':'Govt',
                                   }, 
                            headers=headers)
    
    response = client.get('user/me/stats', headers=headers)
    data = response.json()


    assert response.status_code == 200
    assert isinstance(data, dict)


    
