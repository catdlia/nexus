import pytest
from fastapi.testclient import TestClient
from backend.main import app

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client

def test_healthz_endpoint(client):
    response = client.get("/healthz")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "nexus-backend"
    assert "models_zoo" in data
    assert "judge_model" in data

def test_consensus_models_endpoint(client):
    response = client.get("/api/v1/consensus/models")
    assert response.status_code == 200
    data = response.json()
    assert "models_zoo" in data
    assert len(data["models_zoo"]) > 0
    assert "judge_model" in data

def test_widget_data_endpoint(client):
    job_id = "test-job-987"
    response = client.get(f"/api/v1/widget/{job_id}/data")
    assert response.status_code == 200
    data = response.json()
    assert data["job_id"] == job_id
    assert "metrics" in data
    assert len(data["metrics"]) >= 3
    assert "table" in data
    assert len(data["table"]["headers"]) > 0
    assert "chart" in data
    assert data["chart"]["chart_type"] == "bar"

def test_breakpoint_resume_endpoint(client):
    job_id = "test-breakpoint-job"
    response = client.post(f"/api/v1/agent/{job_id}/resume", json={
        "job_id": job_id,
        "node_id": "step_2",
        "approved": True,
        "feedback": "Approved by supervisor"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["job_id"] == job_id
    assert data["approved"] is True

def test_html_widget_page(client):
    job_id = "agent-alpha-demo"
    response = client.get(f"/api/v1/widget/{job_id}")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "NEXUS AUTONOMOUS AGENT" in response.text

def test_deploy_agent_endpoint(client):
    agent_id = "ag_deploy_test"
    response = client.post(f"/api/v1/agents/{agent_id}/deploy")
    assert response.status_code == 200
    data = response.json()
    assert "api_key" in data
    assert data["api_key"].startswith("nxs_live_")
    assert "iframe_code" in data
    assert "widget_script" in data

def test_workflow_status_and_execute_endpoints(client):
    # Test execute
    exec_resp = client.post("/api/v1/workflow/execute", json={"config_path": "backend/configs/sample.yaml"})
    assert exec_resp.status_code == 200
    exec_data = exec_resp.json()
    assert exec_data["status"] == "started"
    job_id = exec_data["job_id"]

    # Test status lookup
    status_resp = client.get(f"/api/v1/workflow/status/{job_id}")
    assert status_resp.status_code == 200
    status_data = status_resp.json()
    assert status_data["job_id"] == job_id
    assert status_data["status"] == "processing"

    # Test unknown job status
    unknown_resp = client.get("/api/v1/workflow/status/non-existent-job-xyz")
    assert unknown_resp.status_code == 200
    assert unknown_resp.json()["status"] == "idle"

def test_breakpoint_resume_unpaused_job(client):
    job_id = "job-never-paused-456"
    resp = client.post(f"/api/v1/agent/{job_id}/resume", json={
        "job_id": job_id,
        "node_id": "step_1",
        "approved": True
    })
    assert resp.status_code == 200
    assert resp.json()["status"] == "not_paused"
