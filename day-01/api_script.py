import json
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


@dataclass
class User:
    id: int
    name: str
    username: str
    email: str


def fetch_user(user_id: int) -> User:
    """Fetch a user from a public JSON API."""

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        with urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        return User(
            id=data["id"],
            name=data["name"],
            username=data["username"],
            email=data["email"],
        )

    except HTTPError as error:
        raise RuntimeError(f"HTTP error: {error.code}") from error

    except URLError as error:
        raise RuntimeError(f"Network error: {error.reason}") from error

    except (json.JSONDecodeError, KeyError, TypeError) as error:
        raise RuntimeError(f"Invalid API response: {error}") from error


def main() -> None:
    try:
        user = fetch_user(1)
        print("User fetched successfully!")
        print(user)

    except RuntimeError as error:
        print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
