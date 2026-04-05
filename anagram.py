from collections import Counter

def is_anagram_counter(s1, s2):
    return Counter(s1.lower().replace(" ", "")) == Counter(s2.lower().replace(" ", ""))

def is_anagram(s1, s2):
    d1 = {}
    d2 = {}

    for e in s1.lower():
       d1[e] = d1.get(e, 0) + 1 

    for e in s2.lower():
        d2[e] = d2.get(e, 0) + 1
  
    if d1.get(" "):
        del d1[" "]
    if d2.get(" "):
        del d2[" "]

    return d1 == d2

print(is_anagram_counter("listen", "silent"))
print(is_anagram_counter("hello", "world"))
print(is_anagram_counter("Astronomer", "Moon starer"))

