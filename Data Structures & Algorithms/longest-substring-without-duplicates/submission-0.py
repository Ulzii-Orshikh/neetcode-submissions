class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        holder = set()
        back = 0

        for right in range(len(s)): 
            while s[right] in holder:
                holder.remove(s[left])
                left = left + 1

            holder.add(s[right])

            if right - left + 1 > back : 
                back = right - left + 1

        return back