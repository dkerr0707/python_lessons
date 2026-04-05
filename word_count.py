import string

def word_count(s):
    result = {}
    split = s.lower().split()
    for e in split:
        e = e.strip(string.punctuation)
        result[e] = result.get(e, 0) + 1

    return result

data = "The cat, sat on the mat the cat"
print(data)
print(word_count(data))

