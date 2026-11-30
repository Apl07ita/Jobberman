from .conftest import create_test_user , login_user, auth_header 
from fastapi.testclient import TestClient
import pytest



def test_get_jobs_empty(client: TestClient):
    response = client.get('/')

    assert response.status_code == 200
    data = response.json()
    assert data == []

def test_get_jobs_not_found(client: TestClient):
    response = client.get('/applications/100')

    assert response.status_code == 404
    assert response.json()['detail'] == 'Application not found'


def test_create_applications_success(client: TestClient):
    user = create_test_user(client)
    token = login_user(client)
    headers = auth_header(token)

    response = client.post('/applications/',
                           json={'position':'SWE', 
                                    'industry':'Tech',
                                    'location':'TX',
                                    'date_applied':'2026-01-01',
                                    'salary': 100000,
                                    'status':'Pending',
                                    'company':'Meta',
                                   }, 
                            headers=headers)
    
    
    assert response.status_code == 201 , f'failed to upload application data: {response.text, token, headers}'
    data = response.json()
    assert data['position'] == 'SWE'
    assert data['user_id'] ==  user['id']
    assert isinstance(data, dict)


def test_create_applications_unauthorized(client: TestClient):
        response = client.post('/applications/', json={'position': 'SWE'})

        assert response.status_code == 401

def test_update_applications_success(client: TestClient):
    user = create_test_user(client)
    token = login_user(client)
    headers = auth_header(token)

    response = client.post('applications/',
                           json={'position':'SWE', 
                                    'industry':'Tech',
                                    'location':'TX',
                                    'date_applied':'2026-01-01',
                                    'salary': 100000,
                                    'status':'Pending',
                                    'company':'Meta',
                                   }, 
                            headers=headers)
    application_id = response.json()['id']

    response = client.patch(f'applications/{application_id}', json={'position': 'CSEC'}, headers=headers)

    assert response.status_code == 200 , f'failed to update application data: {response.text, application_id}'
    data = response.json()
    assert data['position'] == 'CSEC'