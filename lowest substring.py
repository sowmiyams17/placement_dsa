def lengthOfLongestSubstring(s):
    seen = {}
    left = 0
    longest = 0

    for right in range(len(s)):
        if s[right] in seen and seen[s[right]] >= left:
            left = seen[s[right]] + 1

        seen[s[right]] = right
        longest = max(longest, right - left + 1)

    return longest

print(lengthOfLongestSubstring("abcabcbb"))
