def register_and_login(client, username="tester", email="tester@example.com"):
    response = client.post("/auth/register", json={
        "username": username,
        "email": email,
        "password": "StrongPass123",
    })
    assert response.status_code == 201
    response = client.post("/auth/login", json={
        "email": email,
        "password": "StrongPass123",
    })
    assert response.status_code == 200
    return response.json()["access_token"]


def test_register_login_and_me(client):
    token = register_and_login(client)
    response = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["email"] == "tester@example.com"
    assert "hashed_password" not in response.json()


def test_task_crud(client):
    token = register_and_login(client)
    headers = {"Authorization": f"Bearer {token}"}
    created = client.post("/tasks/", headers=headers, json={
        "title": "Test vazifa",
        "description": "API test",
        "status": "New",
        "priority": "High",
        "deadline": "2030-01-01T12:00:00",
    })
    assert created.status_code == 201
    task_id = created.json()["id"]

    assert client.get(f"/tasks/{task_id}", headers=headers).status_code == 200
    updated = client.put(f"/tasks/{task_id}", headers=headers, json={"status": "Completed"})
    assert updated.status_code == 200
    assert updated.json()["status"] == "Completed"
    assert client.delete(f"/tasks/{task_id}", headers=headers).status_code == 204


def test_users_cannot_access_other_users_tasks(client):
    token_a = register_and_login(client, "user_a", "a@example.com")
    token_b = register_and_login(client, "user_b", "b@example.com")
    task = client.post("/tasks/", headers={"Authorization": f"Bearer {token_a}"}, json={
        "title": "Private task",
        "deadline": "2030-01-01T12:00:00",
    }).json()
    response = client.get(
        f"/tasks/{task['id']}",
        headers={"Authorization": f"Bearer {token_b}"},
    )
    assert response.status_code == 404


def test_tasks_require_authentication(client):
    assert client.get("/tasks/").status_code == 401
