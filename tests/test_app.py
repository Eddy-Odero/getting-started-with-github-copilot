from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_get_activities():
    # Arrange
    endpoint = "/activities"

    # Act
    response = client.get(endpoint)

    # Assert
    assert response.status_code == 200

    data = response.json()
    assert "Chess Club" in data
    assert isinstance(data["Chess Club"]["participants"], list)


def test_signup_new_participant():
    # Arrange
    email = "test_signup@example.com"
    signup_endpoint = "/activities/Chess%20Club/signup"
    activities_endpoint = "/activities"

    # Act
    response = client.post(signup_endpoint, params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {email} for Chess Club"

    activities = client.get(activities_endpoint).json()
    assert email in activities["Chess Club"]["participants"]

    # Cleanup
    client.delete("/activities/Chess%20Club/participants", params={"email": email})


def test_signup_duplicate_participant():
    # Arrange
    email = "duplicate@example.com"
    signup_endpoint = "/activities/Chess%20Club/signup"
    client.post(signup_endpoint, params={"email": email})

    # Act
    response = client.post(signup_endpoint, params={"email": email})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"

    # Cleanup
    client.delete("/activities/Chess%20Club/participants", params={"email": email})


def test_unregister_participant():
    # Arrange
    email = "test_unregister@example.com"
    signup_endpoint = "/activities/Chess%20Club/signup"
    unregister_endpoint = "/activities/Chess%20Club/participants"
    activities_endpoint = "/activities"

    client.post(signup_endpoint, params={"email": email})

    # Act
    response = client.delete(unregister_endpoint, params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from Chess Club"

    activities = client.get(activities_endpoint).json()
    assert email not in activities["Chess Club"]["participants"]


def test_unregister_missing_participant():
    # Arrange
    unregister_endpoint = "/activities/Chess%20Club/participants"
    missing_email = "missing@example.com"

    # Act
    response = client.delete(unregister_endpoint, params={"email": missing_email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found in this activity"
