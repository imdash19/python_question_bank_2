# Define a global variable global_var = 10. Write a function that successfully changes the value of this global variable to 20.

global_var = 10

def modify_global():
    global global_var
    global_var = 20


if __name__ == "__main__":
    print("Before modification:", global_var)

    modify_global()

    print("After modification:", global_var)
