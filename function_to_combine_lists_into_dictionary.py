# Given two lists of the same length, one containing keys and the other containing values. combine them into a single dictionary.

def combine_lists(keys, values):
    return dict(zip(keys, values))


if __name__ == "__main__":
    keys = input("Enter keys separated by spaces: ").split()
    values = input("Enter values separated by spaces: ").split()

    if len(keys) == len(values):
        result = combine_lists(keys, values)
        print("Combined dictionary:", result)
    else:
        print("Both lists must have the same length.")
