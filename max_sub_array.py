
def max_sub_array_fast(a):
    current = a[0]
    best = a[0]

    for x in a[1:]:
        print(f"x={x} current=max({x}, {current+x})={max(x, current+x)} best={best}")
        current = max(x, current + x)
        best = max(best, current)

    return best    

def max_sub_array(a):
    start = 0
    end = len(a)
    max_sum = 0

    for i in range(len(a)):
        for j in range(i+1, len(a)+1):
            sub_list = a[i:j]
            print(f"{i} {j} - {sub_list}")
            if sum(sub_list) > max_sum:
                max_sum = sum(sub_list)
                print(max_sum)
                start = i
                end = j

    return a[start:end:]

result = max_sub_array_fast([-2, 1, -3, 4, -1, 2, 1, -5, 4])
print(result)

