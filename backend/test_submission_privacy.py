def login_headers(client, email):
    client.post("/signup", json={"email": email, "password": "testpass123"})
    res = client.post("/login", json={"email": email, "password": "testpass123"})
    return {"Authorization": f"Bearer {res.json()['access_token']}"}


def test_submission_history_is_private_per_user(client, auth_headers):
    problem = client.post(
        "/problems",
        json={"title": "Private History", "difficulty": "Easy", "topic": "Arrays"},
        headers=auth_headers,
    ).json()
    client.post(
        "/submissions",
        json={"problem_id": problem["id"], "code": "secret", "language": "python", "rating": "good"},
        headers=auth_headers,
    )

    mine = client.get(f"/problems/{problem['slug']}/submissions", headers=auth_headers)
    assert len(mine.json()) == 1

    other = login_headers(client, "other@example.com")
    theirs = client.get(f"/problems/{problem['slug']}/submissions", headers=other)
    assert theirs.status_code == 200
    assert theirs.json() == []


def test_submission_history_requires_login(client):
    res = client.get("/problems/anything/submissions")
    assert res.status_code == 401