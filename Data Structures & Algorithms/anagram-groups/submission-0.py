class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}  # Plain dictionary
        
        #Sorts each word to see if they are an anagram - can be switched around using the same letters
        for word in strs:
            sorted_chars = sorted(word)          # e.g. ['a', 'e', 't']
            key = "".join(sorted_chars)          # e.g. "aet"

            if key not in groups:
                groups[key] = []          # Make a new bucket for each new/unique key
            groups[key].append(word)      # Drop the word in its bucket
                                    # e.g. tea goes into the 'aet' bucket
                                    
        return list(groups.values())             # Return just the buckets