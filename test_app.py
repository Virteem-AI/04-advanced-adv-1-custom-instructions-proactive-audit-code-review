from app import app, tasks


def test_create_task():
    tasks.clear()
    app.config["TESTING"] = True
    with app.test_client() as client:
        response = client.post("/tasks", json={"title": "Audit me"})
        assert response.status_code == 200
        assert response.get_json()["title"] == "Audit me"


def test_list_tasks():
    tasks.clear()
    tasks.append({"id": 1, "title": "Existing", "status": "todo"})
    app.config["TESTING"] = True
    with app.test_client() as client:
        response = client.get("/tasks")
        assert response.status_code == 200
        assert len(response.get_json()) == 1
