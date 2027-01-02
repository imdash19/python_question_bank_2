# Write a function that flattens a list of arbitrary depth. The list may contain integers or other lists, which in turn may contain even more lists (e.g., [1, [2, [3, 4]]]).

def flatten_list(nested_list):
    result = []

    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)

    return result


if __name__ == "__main__":
    nested_list = [1, [2, [3, 4], 5], [6, [7, 8]]]

    result = flatten_list(nested_list)

    print("Flattened list:", result)
