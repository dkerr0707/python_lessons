input_list = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

print(input_list)

def dedupe(l):
    seen = set()
    new_list = []
    for e in l:
        if e not in seen:
            seen.add(e)
            new_list.append(e)

    return new_list

print(dedupe(input_list))

