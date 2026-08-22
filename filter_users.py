"""Filter users from users.json by name."""

import json


def load_users():
    """Load and return the users from the JSON file."""
    with open("users.json", "r") as file:
        return json.load(file)


def filter_users_by_name(users, name):
    """Return users whose name matches the given name."""
    return [
        user
        for user in users
        if user["name"].lower() == name.lower()
    ]


def main():
    """Run the user filtering program."""
    users = load_users()

    filter_option = input(
        "What would you like to filter by? "
        "(Currently, only 'name' is supported): "
    ).strip().lower()

    if filter_option == "name":
        name_to_search = input(
            "Enter a name to filter users: "
        ).strip()

        filtered_users = filter_users_by_name(users, name_to_search)

        for user in filtered_users:
            print(user)
    else:
        print("Filtering by that option is not yet supported.")


if __name__ == "__main__":
    main()
