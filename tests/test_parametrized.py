import pytest
import requests

@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),      # существующий пост → 200
    (999999, 404), # несуществующий → 404
    (0, 404),      # ноль → 404
    (-1, 404),     # отрицательное число → 404
    ("abc", 404),  # буквы вместо цифр → 404
])
def test_get_post_by_id(post_id, expected_status):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)
    assert response.status_code == expected_status