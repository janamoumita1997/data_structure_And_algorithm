"""
find the highest frequency charecter of a given string.

short description of the problem: Given a string s, retrun the charecter with highest frequency. IF two or more letter have the same frequency the hoose any of them.

s = "aababcaab"
return output : a
"""
s = "aababcaab"

char_freq = {}
for char in s:
    if char in char_freq:
        char_freq[char] += 1
    else:
        char_freq[char] = 1

maxmimum_char = "" 
maxmimum = 0    
for i in char_freq:
    if char_freq[i] > maxmimum:
        maxmimum = char_freq[i]
        maxmimum_char = i

print(maxmimum_char)