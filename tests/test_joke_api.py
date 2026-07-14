import requests

def test_random_joke_status():
    url = "https://official-joke-api.appspot.com/random_joke"

    response = requests.get(url)

    assert response.status_code == 200

def test_random_joke_has_text():
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    data = response.json()

    assert  "setup"  in data
    assert "punchline" in data
    assert len(data["setup"]) > 0
    assert len(data["punchline"]) > 0

def test_two_jokes_are_different():
    url = "https://official-joke-api.appspot.com/random_joke"

    response1 = requests.get(url)
    joke1 = response1.json()

    response2 = requests.get(url)
    joke2 = response2.json()

    assert joke1["setup"] != joke2["setup"]
    assert joke1["punchline"] != joke2["punchline"]

def test_joke_length_reasonablr():
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    data = response.json()

    #шутка не короче 3 символов
    assert len(data["setup"]) >= 3
    assert len(data["punchline"]) >= 3

    #шутка не более 500 символов
    assert len(data["setup"]) <= 500
    assert len(data["punchline"]) <= 500