# filter_by_age.py
# Erstellt: 22.08.26 um 21:22
# Autor: natalya
# Projekt: Branching-Out

import json


def filter_users_by_name(name):
    with open("users.json", "r") as file:
        users = json.load(file)
    
    filtered_users = [user for user in users if user["name"].lower() == name.lower()]
    
    if filtered_users:
        for user in filtered_users:
            print(user)
    else:
        print(f"No users found with name '{name}'")


def filter_users_by_age(age):
    with open("users.json", "r") as file:
        users = json.load(file)
    
    filtered_users = [user for user in users if user["age"] == age]
    
    if filtered_users:
        for user in filtered_users:
            print(user)
    else:
        print(f"No users found with age {age}")


def filter_users_by_age_range(min_age, max_age):
    with open("users.json", "r") as file:
        users = json.load(file)
    
    filtered_users = [user for user in users if min_age <= user["age"] <= max_age]
    
    if filtered_users:
        print(f"Users between ages {min_age} and {max_age}:")
        for user in filtered_users:
            print(user)
    else:
        print(f"No users found between ages {min_age} and {max_age}")


if __name__ == "__main__":
    print("Filter options:")
    print("1. Name")
    print("2. Exact Age")
    print("3. Age Range")
    
    filter_option = input(
            "What would you like to filter by? (Enter 'name', 'age', or 'range'): "
            ).strip().lower()
    
    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search)
    
    elif filter_option == "age":
        try:
            age_to_search = int(input("Enter an age to filter users: ").strip())
            filter_users_by_age(age_to_search)
        except ValueError:
            print("Please enter a valid number for age.")
    
    elif filter_option == "range":
        try:
            min_age = int(input("Enter minimum age: ").strip())
            max_age = int(input("Enter maximum age: ").strip())
            if min_age <= max_age:
                filter_users_by_age_range(min_age, max_age)
            else:
                print("Minimum age must be less than or equal to maximum age.")
        except ValueError:
            print("Please enter valid numbers for age range.")
    
    else:
        print(
                "Filtering by that option is not supported. Please choose 'name', 'age', or 'range'."
                )
