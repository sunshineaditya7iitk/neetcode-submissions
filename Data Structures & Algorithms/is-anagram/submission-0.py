class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False

        map1 = {}
        map2 = {}
        #build first hash map
        for ch in s :
            map1[ch] = map1.get(ch,0)+1

        #build second hash map
        for ch in t :
            map2[ch] = map2.get(ch,0)+1
            
        # compare both hashmap
        return map1 == map2