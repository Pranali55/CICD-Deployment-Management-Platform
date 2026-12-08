def create_project(client):
    response=client.post("/api/projects",json={
        "name":"Demo Portal","repository_url":"https://github.com/example/demo",
        "default_branch":"main","environment":"staging","description":"Test project"
    })
    assert response.status_code==201
    return response.json()

def test_health(client):
    assert client.get("/health").json()["status"]=="ok"

def test_create_project_and_dashboard(client):
    project=create_project(client)
    assert project["name"]=="Demo Portal"
    summary=client.get("/api/dashboard/summary").json()
    assert summary["total_projects"]==1

def test_demo_deployment_and_logs(client):
    project=create_project(client)
    run=client.post(f"/api/projects/{project['id']}/deployments",json={
        "branch":"feature/demo","commit_sha":"abc123","environment":"staging","triggered_by":"test"
    })
    assert run.status_code==201
    assert run.json()["status"]=="succeeded"
    logs=client.get(f"/api/deployments/{run.json()['id']}/logs")
    assert logs.status_code==200
    assert len(logs.json())>=4
