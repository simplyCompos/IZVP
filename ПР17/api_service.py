import urllib.request
import json

from user import User


API_URL = "https://jsonplaceholder.typicode.com/users"


def get_users():
    try:
        request = urllib.request.Request(
            API_URL,
            headers={"User-Agent": "Python User Directory"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            if response.status != 200:
                raise Exception("Помилка сервера")

            data = json.loads(response.read().decode("utf-8"))

        if not isinstance(data, list):
            raise ValueError("Неправильний формат відповіді")

        users = []

        for item in data:
            user = User(
                item["name"],
                item["email"],
                item["address"]["city"]
            )

            users.append(user)

        return users

    except Exception as error:
        raise Exception(f"Не вдалося завантажити користувачів: {error}")
