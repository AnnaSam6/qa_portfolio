import requests


def test_full_post_lifecycle(base_url):
    # CREATE
    url = f"{base_url}/posts"
    payload = {"title": "Временный пост", "body": "Будет удален", "userId": 1}
    create_response = requests.post(url, json=payload)
    assert create_response.status_code == 201

    created_post = create_response.json()
    post_id = created_post["id"]
    print(f"Симуляция: создан пост с id={post_id}")

    # DELETE
    delete_response = requests.delete(f"{base_url}/posts/{post_id}")
    assert delete_response.status_code == 200