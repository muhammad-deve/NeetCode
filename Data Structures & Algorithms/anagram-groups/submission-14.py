from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = defaultdict(list)

        for word in strs:
            freq_word = [0] * 26
            for ch in word:
                freq_word[ord(ch) - ord('a')] += 1
            
            hash_map[tuple(freq_word)].append(word)
        
        return list(hash_map.values())