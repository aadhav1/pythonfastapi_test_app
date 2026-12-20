import pytest
from fastapi.testclient import TestClient
from app.main import app, tasks
import app.main as main

@pytest.fixture()
def client():
    tasks.clear()
    main.next_id = 1
    with TestClient(app) as test_client:
        yield test_client
    tasks.clear()
