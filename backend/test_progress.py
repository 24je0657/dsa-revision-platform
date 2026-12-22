from datetime import timedelta

from models import ProgressDB


def create_problem(client, auth_headers, title="Two Sum"):
    res = client.post(
        "/problems",
        json={"title": title, "difficulty": "Easy", "topic": "Arrays"},
        headers=auth_headers,
    )
    return res.json()


def submit(client, auth_headers, problem_id, rating="good"):
    return client.post(
        "/submissions",
        json={"problem_id": problem_id, "code": "x", "language": "python", "rating": rating},
        headers=auth_headers,
    )


def get_progress(db_session, problem_id):
    return db_session.query(ProgressDB).filter(ProgressDB.problem_id == problem_id).first()


def test_first_good_rating_schedules_two_days(client, auth_headers, db_session):
    problem = create_problem(client, auth_headers)
    submit(client, auth_headers, problem["id"], "good")
    assert get_progress(db_session, problem["id"]).interval_days == 2


def test_first_again_rating_stays_one_day(client, auth_headers, db_session):
    problem = create_problem(client, auth_headers)
    submit(client, auth_headers, problem["id"], "again")
    assert get_progress(db_session, problem["id"]).interval_days == 1


def test_repeated_good_grows_interval(client, auth_headers, db_session):
    problem = create_problem(client, auth_headers)
    submit(client, auth_headers, problem["id"], "good")
    submit(client, auth_headers, problem["id"], "good")
    assert get_progress(db_session, problem["id"]).interval_days == 4


def test_again_resets_after_growth(client, auth_headers, db_session):
    problem = create_problem(client, auth_headers)
    submit(client, auth_headers, problem["id"], "good")
    submit(client, auth_headers, problem["id"], "good")
    submit(client, auth_headers, problem["id"], "again")
    assert get_progress(db_session, problem["id"]).interval_days == 1


def test_hard_keeps_interval(client, auth_headers, db_session):
    problem = create_problem(client, auth_headers)
    submit(client, auth_headers, problem["id"], "good")
    submit(client, auth_headers, problem["id"], "hard")
    assert get_progress(db_session, problem["id"]).interval_days == 2


def test_next_review_due_matches_interval(client, auth_headers, db_session):
    problem = create_problem(client, auth_headers)
    submit(client, auth_headers, problem["id"], "good")
    progress = get_progress(db_session, problem["id"])
    assert progress.next_review_due - progress.last_attempted == timedelta(days=progress.interval_days)


def test_invalid_rating_is_rejected(client, auth_headers, db_session):
    problem = create_problem(client, auth_headers)
    res = submit(client, auth_headers, problem["id"], "perfect")
    assert res.status_code == 422
    assert get_progress(db_session, problem["id"]) is None


def test_missing_rating_is_rejected(client, auth_headers):
    problem = create_problem(client, auth_headers)
    res = client.post(
        "/submissions",
        json={"problem_id": problem["id"], "code": "x", "language": "python"},
        headers=auth_headers,
    )
    assert res.status_code == 422


def test_import_never_reschedules_an_existing_review(client, auth_headers, db_session):
    payload = {
        "title": "Imported One",
        "difficulty": "Easy",
        "topic": "Arrays",
        "solution_code": "print(1)",
        "language": "python",
    }
    problem = client.post("/problems", json=payload, headers=auth_headers).json()
    assert get_progress(db_session, problem["id"]).interval_days == 1

    submit(client, auth_headers, problem["id"], "good")
    assert get_progress(db_session, problem["id"]).interval_days == 2

    client.post("/problems", json=payload, headers=auth_headers)  # import it again
    assert get_progress(db_session, problem["id"]).interval_days == 2