# Merge two separate lists into a single, unified list.

def merge_lists(list1, list2):
    merged_list = list1 + list2
    return merged_list


if __name__ == "__main__":
    list1 = list(map(int, input("Enter first list elements: ").split()))
    list2 = list(map(int, input("Enter second list elements: ").split()))

    print("Merged list:", merge_lists(list1, list2))
