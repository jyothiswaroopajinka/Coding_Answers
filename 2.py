def length_longest_substring(s):
    val = {}
    start = 0
    ans = 0
    for i, t in enumerate(s):
        if t in val and val[t] >= start:
            start = val[t] + 1

        val[t] = i
        ans = max(ans, i - start +1)
        #print(ans)
    return ans
    
s = "abcabcbb"
print(length_longest_substring(s)) 

s = "bbbbb"
print(length_longest_substring(s)) 
