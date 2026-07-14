import requests


def test_get_nonexistent_post():
    """Негативный: запрос несуществующего поста → 404"""
    url = "https://jsonplaceholder.typicode.com/posts/999999"
    response = requests.get(url)

    assert response.status_code == 404
    assert response.json() == {}  # тело ответа пустое


def test_create_post_without_title():
    """Негативный: создание поста без обязательного поля title (API всё равно создаст)"""
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {"body": "Текст без заголовка", "userId": 1}
    response = requests.post(url, json=payload)

    assert response.status_code == 201  # учебное API не требует title
    assert response.json()["id"] is not None