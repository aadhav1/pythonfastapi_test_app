def test_health_endpoint_returns_environment(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert "environment" in response.json()

def test_create_and_get_task(client):
    created = client.post("/tasks", json={
        "title": "Learn deployment",
        "description": "Deploy to DEV first"
    })
    assert created.status_code == 201
    task_id = created.json()["id"]

    fetched = client.get(f"/tasks/{task_id}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == "Learn deployment"

def test_list_tasks(client):
    client.post("/tasks", json={"title": "Task one"})
    client.post("/tasks", json={"title": "Task two"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_update_task(client):
    created = client.post("/tasks", json={"title": "Old title"})
    task_id = created.json()["id"]

    updated = client.put(f"/tasks/{task_id}", json={
        "title": "New title",
        "description": "Updated",
        "completed": True
    })
    assert updated.status_code == 200
    assert updated.json()["title"] == "New title"
    assert updated.json()["completed"] is True

def test_delete_task(client):
    created = client.post("/tasks", json={"title": "Delete me"})
    task_id = created.json()["id"]

    deleted = client.delete(f"/tasks/{task_id}")
    assert deleted.status_code == 204
    assert client.get(f"/tasks/{task_id}").status_code == 404

def test_unknown_task_returns_404(client):
    response = client.get("/tasks/999")
    assert response.status_code == 404

def test_empty_title_is_rejected(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422
