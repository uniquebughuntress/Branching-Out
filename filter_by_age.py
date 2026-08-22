# filter_by_age.py
# Erstellt: 22.08.26 um 21:22
# Autor: natalya
# Projekt: Branching-Out

"""Filter users from users.json by name or age."""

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


def filter_users_by_age(users, age):
    """Return users whose age matches the given age."""
    return [
        user
        for user in users
        if user["age"] == age
    ]


def filter_users_by_age_range(users, min_age, max_age):
    """Return users whose age is within the given range."""
    return [
        user
        for user in users
        if min_age <= user["age"] <= max_age
    ]


def main():
    """Run the user filtering program."""
    users = load_users()

    print("Filter options:")
    print("1. Name")
    print("2. Exact Age")
    print("3. Age Range")

    filter_option = input(
        "What would you like to filter by? "
        "(Enter 'name', 'age', or 'range'): "
    ).strip().lower()

    if filter_option == "name":
        name_to_search = input(
            "Enter a name to filter users: "
        ).strip()

        filtered_users = filter_users_by_name(users, name_to_search)

    elif filter_option == "age":
        try:
            age_to_search = int(
                input("Enter an age to filter users: ").strip()
            )
        except ValueError:
            print("Please enter a valid number for age.")
            return

        filtered_users = filter_users_by_age(users, age_to_search)

    elif filter_option == "range":
        try:
            min_age = int(input("Enter minimum age: ").strip())
            max_age = int(input("Enter maximum age: ").strip())
        except ValueError:
            print("Please enter valid numbers for age range.")
            return

        if min_age > max_age:
            print(
                "Minimum age must be less than or equal to "
                "maximum age."
            )
            return

        filtered_users = filter_users_by_age_range(
            users,
            min_age,
            max_age,
        )

    else:
        print(
            "Filtering by that option is not supported. "
            "Please choose 'name', 'age', or 'range'."
        )
        return

    if filtered_users:
        for user in filtered_users:
            print(user)
    else:
        print("No matching users found.")


if __name__ == "__main__":
    main()
