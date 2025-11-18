def print_list_info(lst):
    print(f"List Length: {len(lst)}")
    print(f"First Element: {lst[0] if lst else 'List is empty'}")
    print(f"Last Element: {lst[-1] if lst else 'List is empty'}")
    for index, item in enumerate(lst):
        print(f"Item {index}: {item}, Type: {type(item)}")

def set_operations(set1, set2):
    print(f"Union: {set1 | set2}")
    print(f"Intersection: {set1 & set2}")
    print(f"Difference (set1 - set2): {set1 - set2}")
    print(f"Symmetric Difference: {set1 ^ set2}")

