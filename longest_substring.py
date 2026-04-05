
def substring_fast(s):
    if len(s) == 0:
        return 0
    
    start = 0
    end = 0
    seen = set()
    seen.add(s[0])
    current_max = 1

    for i in range(1, len(s)):
        while s[i] in seen:
            seen.remove(s[start])
            start += 1
        seen.add(s[i])
        end = i
        current_max = max(current_max, end - start +1)

    return current_max

def no_repeat_chars(s):
    chars = set() 
    for e in s:
        if e in chars:
            return False
        else:
            chars.add(e)

    return True

def longest_substring_length(s): # without repeats
    max_length = 0
    for i in range(len(s)):
        for j in range(i+1, len(s)+1):
            sub = s[i:j]
            print(sub)
            if no_repeat_chars(sub) and len(sub) > max_length:
                max_length = len(sub)
                print("* ", sub)
        
    return max_length

print("--> ", substring_fast("abcabcbb"))
print("--> ", substring_fast("bbbbb"))
print("--> ", substring_fast("pwwkew"))
