"""
Find all pallindromic substrings of a given string S.
Given a string s, return the number of pallindromic substrings in it.

Input = "abc"
pallindromic substrings are : "a","b","c"
count  = 3
"""
s = "abc"
count = 0


for i in range(len(s)):
    l = r = i
    while l>= 0 and r< len(s) and s[l] == s[r]:
        count += 1
        l -= 1
        r += 1

for i in range(len(s)):
    l = i
    r = i+1
    while l>= 0 and r< len(s) and s[l] == s[r]:
        count += 1
        l -= 1
        r += 1  
print("Pallindrom count : ",count)