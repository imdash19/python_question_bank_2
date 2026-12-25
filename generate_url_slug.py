# Write a function slugify(title) that turns a title into a URL slug: lowercase, accents removed, every run of characters that aren’t letters or digits replaced by a single hyphen, and no hyphens at the start or end.

import unicodedata
import re

def slugify(title):
    title = unicodedata.normalize("NFKD", title)
    title = "".join(char for char in title if not unicodedata.combining(char))
    title = title.lower()
    title = re.sub(r"[^a-z0-9]+", "-", title)
    return title.strip("-")


if __name__ == "__main__":
    title = input("Enter a title: ")
    print("URL Slug:", slugify(title))
