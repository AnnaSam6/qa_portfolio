import requests


def test_get_post(base_url):
    url = f"{base_url}/posts/1"
    response = requests.get(url)

    assert response.status_code == 200
    assert response.json()["id"] == 1
    # Новые проверки
    assert "application/json" in response.headers["Content-Type"]
    assert response.elapsed.total_seconds() < 2.0


def test_create_post(base_url):
    url = f"{base_url}/posts"
    payload = {"title": "Мой пост", "body": "Текст", "userId": 1}
    response = requests.post(url, json=payload)

    assert response.status_code == 201
    assert response.json()["id"] is not None


def test_update_post(base_url):
    url = f"{base_url}/posts/1"
    payload = {"id": 1, "title": "Новый заголовок", "body": "Новый текст", "userId": 1}
    response = requests.put(url, json=payload)

    assert response.status_code == 200
    assert response.json()["title"] == "Новый заголовок"


def test_delete_post(base_url):
    url = f"{base_url}/posts/1"
    response = requests.delete(url)

    assert response.status_code == 200