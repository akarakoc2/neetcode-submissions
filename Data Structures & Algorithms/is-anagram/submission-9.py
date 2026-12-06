class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        t_dict = {}
        s_dict = {}


        for i in range(len(s)):

            s_dict[s[i]] = s_dict.get(s[i], 0) + 1


        for j in range(len(t)):

            t_dict[t[j]] = t_dict.get(t[j], 0) + 1


        return True if t_dict == s_dict else False