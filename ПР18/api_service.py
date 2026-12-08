import urllib.request
import urllib.error
import socket
import json

from user import User


API_URL = "https://jsonplaceholder.typicode.com/users"


# Окремий тип помилки HTTP
class ApiHttpError(Exception):
    pass


# Окремий тип помилки мережі
class ApiNetworkError(Exception):
    pass


def get_users():
    request = urllib.request.Request(
        API_URL,
        headers={"User-Agent": "Python User Directory"}
    )

    try:
        # Надсилаємо GET-запит
        with urllib.request.urlopen(request, timeout=10) as response:

            # Перевіряємо HTTP-статус до обробки JSON
            if response.status != 200:
                raise ApiHttpError(
                    f"Помилка HTTP {response.status}."
                )

            # Отримуємо та обробляємо JSON
            data = json.loads(
                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as error:
        if error.code == 404:
            raise ApiHttpError(
                "Помилка HTTP 404. Дані не знайдено."
            )
        else:
            raise ApiHttpError(
                f"Помилка HTTP {error.code}. Сервер повернув помилку."
            )

    except (urllib.error.URLError, socket.timeout, TimeoutError, OSError):
        raise ApiNetworkError(
            "Не вдалося підключитися до сервера. "
            "Перевірте підключення до інтернету."
        )

    except json.JSONDecodeError:
        raise ApiHttpError(
            "Сервер повернув некоректні дані."
        )

    # Перевіряємо структуру отриманих даних
    if not isinstance(data, list):
        raise ApiHttpError(
            "Сервер повернув дані неправильного формату."
        )

    users = []

    try:
        for item in data:
            user = User(
                item["name"],
                item["email"],
                item["address"]["city"]
            )

            users.append(user)

    except (KeyError, TypeError):
        raise ApiHttpError(
            "Не вдалося обробити дані користувачів."
        )

    return users
