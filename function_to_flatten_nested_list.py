# Take a 2D list (a list containing several lists) and “flatten” it into a single 1D list containing all the individual elements in their original order.

def flatten_list(nested_list):
    return [item for sublist in nested_list for item in sublist]


if __name__ == "__main__":
    nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    result = flatten_list(nested_list)

    print("Flattened list:", result)
