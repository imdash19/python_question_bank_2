# Check if a given URL starts with “https” and ends with “.com”.

def check_url(url):
    if url.startswith("https") and url.endswith(".com"):
        return True
    return False


if __name__ == "__main__":
    url = input("Enter a URL: ")

    if check_url(url):
        print("Valid URL")
    else:
        print("Invalid URL")
