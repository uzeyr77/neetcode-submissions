class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # variable size sliding window problem
        # sliding window technique
        # hash table to keep track of the strings we have seen

        # algorithm:
        # for i in range(len(str))
        # c = str[i]
        # if map contains c:
        #   take snapshot of the current length
        #   curr_length = count
        #   best_length = max(curr_length, best_length)\
        #   move left ptr
        # else:
        # this is a unique char
        # inrement the length of the windows right ptr
        # increment the length we are keeping track with
        if len(s) == 0:
            return 0
        elif len(s) < 2:
            return 1
        
        l = 0
        r = 1
        curr_length = 1
        best_length = 1
        map = {}
        map[s[l]] = 1
        for r in range(1,len(s)):
            c = s[r]
            if c in map:
                while c in map:
                    map.pop(s[l])
                    l += 1
                    curr_length -= 1
                 # reset
            curr_length += 1
            map[c] = 1
            best_length = max(curr_length, best_length)
        return best_length 


