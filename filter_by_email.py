# filter_by_email.py
# Erstellt: 22.08.26 um 21:22
# Autor: natalya
# Projekt: Branching-Out

"""Filter users from users.json by name or email."""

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


def filter_users_by_email(users, email):
    """Return users whose email matches the given email."""
    return [
        user
        for user in users
        if user["email"].lower() == email.lower()
    ]


def main():
    """Run the user filtering program."""
    users = load_users()

    filter_option = input(
        "What would you like to filter by? "
        "(Currently, 'name' and 'email' are supported): "
    ).strip().lower()

    if filter_option == "name":
        name_to_search = input(
            "Enter a name to filter users: "
        ).strip()

        filtered_users = filter_users_by_name(users, name_to_search)

    elif filter_option == "email":
        email_to_search = input(
            "Enter an email to filter users: "
        ).strip()

        filtered_users = filter_users_by_email(users, email_to_search)

    else:
        print("Filtering by that option is not yet supported.")
        return

    for user in filtered_users:
        print(user)


if __name__ == "__main__":
    main()
