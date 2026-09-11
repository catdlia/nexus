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
