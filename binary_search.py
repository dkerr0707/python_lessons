
def binary_search(n, v):
    low = 0
    high = len(n)

    while (high - low) > 0:
        e = (low + high) // 2
        if n[e] == v:
            return e

        if n[e] > v:
            high = e
        else:
            low = e + 1 

    return -1

nums = [1, 3, 5, 7, 9, 11, 13]
print("--> ", binary_search(nums, 1))
print("--> ", binary_search(nums, 3))
print("--> ", binary_search(nums, 5))
print("--> ", binary_search(nums, 7))
print("--> ", binary_search(nums, 9))
print("--> ", binary_search(nums, 11))
print("--> ", binary_search(nums, 13))
print("--> ", binary_search(nums, 19))

