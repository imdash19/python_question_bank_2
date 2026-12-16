# Write create_user(username, /, *, admin=False, active=True) so that username must be passed by position and admin and active must be passed by keyword. Show two valid calls, and catch the TypeError raised by two invalid ones. Requires Python 3.8 or later.

def create_user(username, /, *, admin=False, active=True):
    return {
        "username": username,
        "admin": admin,
        "active": active
    }


if __name__ == "__main__":
    user1 = create_user("Alice")
    user2 = create_user("Bob", admin=True, active=False)

    print("Valid Calls:")
    print(user1)
    print(user2)

    print("\nInvalid Calls:")

    try:
        create_user(username="Charlie")
    except TypeError as e:
        print("Error:", e)

    try:
        create_user("David", True, False)
    except TypeError as e:
        print("Error:", e)
