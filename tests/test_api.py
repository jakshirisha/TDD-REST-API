"""TDD test suite for JSONPlaceholder-style REST API.

RED phase: write failing tests first, then implement app/main.py to pass.
"""

import pytest

RESOURCE_COUNTS = {
    "/posts": 100,
    "/comments": 500,
    "/albums": 100,
    "/photos": 5000,
    "/todos": 200,
    "/users": 10,
}


@pytest.mark.parametrize("endpoint,count", RESOURCE_COUNTS.items())
def test_list_endpoint_returns_expected_count(client, endpoint, count):
    response = client.get(endpoint)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == count


@pytest.mark.parametrize("endpoint", RESOURCE_COUNTS.keys())
def test_get_by_id_returns_item(client, endpoint):
    response = client.get(f"{endpoint}/1")
    assert response.status_code == 200
    item = response.json()
    assert item["id"] == 1


@pytest.mark.parametrize("endpoint", RESOURCE_COUNTS.keys())
def test_get_by_id_not_found(client, endpoint):
    response = client.get(f"{endpoint}/999999")
    assert response.status_code == 404


def test_posts_have_required_fields(client):
    post = client.get("/posts/1").json()
    assert {"id", "userId", "title", "body"}.issubset(post.keys())


def test_users_have_required_fields(client):
    user = client.get("/users/1").json()
    assert {"id", "name", "username", "email"}.issubset(user.keys())


def test_root_lists_resources(client):
    response = client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert "resources" in body
    for endpoint, count in RESOURCE_COUNTS.items():
        assert any(r["path"] == endpoint and r["count"] == count for r in body["resources"])
