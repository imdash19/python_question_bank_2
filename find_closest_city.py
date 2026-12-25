# Given a list of city names, write a function that takes a misspelled city and returns the closest name, or None if nothing is similar enough. The match should ignore case.

from difflib import get_close_matches

def find_closest_city(city, cities):
    matches = get_close_matches(city, cities, n=1, cutoff=0.6)

    if matches:
        return matches[0]

    return None


if __name__ == "__main__":
    cities = input("Enter city names separated by commas: ").split(",")
    cities = [city.strip() for city in cities]

    city = input("Enter a city name: ")

    result = find_closest_city(city, cities)

    print("Closest city:", result)
