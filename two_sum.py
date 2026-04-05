
def two_sum_1(nums, target):
    for i, x in enumerate(nums):
        for j, y in enumerate(nums):
            if (x+y) == target:
                return (i, j)

    return (-1, -1)

def two_sum_2(nums, target):
    already_seen = {}
    for i, x in enumerate(nums):
        if x in already_seen:
            return (already_seen[x], i)
        else:
            already_seen[target - x] = i
        print(already_seen)

    return -1

nums = [2, 3, 5, 7, 11, 15]
target = 9

print(two_sum_2(nums, target))

