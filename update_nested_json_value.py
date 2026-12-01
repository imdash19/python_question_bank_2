# Given a JSON string representing a user profile with nested settings, parse the string and safely update a specific nested value (e.g., changing the “theme” from “light” to “dark”).

import json

json_string = '''
{
    "name": "Rahul",
    "email": "rahul@example.com",
    "settings": {
        "theme": "light",
        "notifications": true,
        "language": "English"
    }
}
'''

try:
    user = json.loads(json_string)

    if isinstance(user, dict) and isinstance(user.get("settings"), dict):
        user["settings"]["theme"] = "dark"

        updated_json = json.dumps(user, indent=4)

        print("Updated User Profile:")
        print(updated_json)
    else:
        print("Invalid user profile structure.")

except json.JSONDecodeError:
    print("Invalid JSON string.")
