# Given a filename as a string, extract only the file extension (e.g., .png or .pdf).

def get_extension(filename):
    return "." + filename.rsplit(".", 1)[-1] if "." in filename else "No extension found"


if __name__ == "__main__":
    filename = input("Enter a filename: ")

    extension = get_extension(filename)

    print("File Extension:", extension)
