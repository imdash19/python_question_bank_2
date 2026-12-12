# Create a function print_info(**kwargs) that accepts an arbitrary number of keyword arguments and prints the key-value pairs.

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


if __name__ == "__main__":
    print_info(name="James", age=25, city="Hyderabad", salary=30000)
  
