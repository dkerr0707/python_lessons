def reverse_string(s):
    result = []
    for i in range(len(s) - 1, -1, -1):
        result.append(s[i])

    return "".join(result)

data = "String to reverse"
print(data)
print(reverse_string(data))

