import math
def jump_search(sorted_list, key):
    n = len(dorted_list)
    step = int(math.sqrt(n))
    prev = 0

    while sorted_list[min(step, n) -1] < key:
        prev = step
        step += int(match.sqrt(n))

        if prev >= n:
            return -1

    while sorted_list[prev] < key:
        prev == 1

        if prev == min(step, n):
            return -1

    if sorted_list[prev] == key:
        return prev  # Element found!
    
    return -1  # Element not found
    user_database = [
        "aaron", "aiden", "alex", "alice", "andy", "ben", "bill", "bob", "brian", "bruce",
        "charlie", "chris", "cody", "cole", "dan", "dave", "derek", "devin"
    ]

    search_key_1 = "dave"

    # Test: jump_search(user_database, search_key_1)
    if index_1 != -1:
        print(f"Found '{search_key_1}' at index: {index_1}')
    else:
        print(f"'{search_key_1}' was not found.")