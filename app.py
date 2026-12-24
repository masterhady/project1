def create_user(name, age, email):
    return {
        "name": name,
        "age": age,
        "email": email
    }

print(create_user("ahmed", 20, "ahmed@gmail.com"))

def create_user_list(list):
    return [create_user(user["name"], user["age"], user["email"]) for user in list]

print(create_user_list([{"name": "ahmed", "age": 20, "email": "ahmed@gmail.com"}, {"name": "ali", "age": 21, "email": "ali@gmail.com"}]))                   