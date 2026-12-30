class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        arr1 = s1.split()
        arr2 = s2.split()
        result = []

        count_arr1 = {}
        count_arr2 = {}

        for ch in arr1:
            if ch not in count_arr1:
                count_arr1[ch] = 1
            else:
                count_arr1[ch] += 1
        
        for ch in arr2:
            if ch not in count_arr2:
                count_arr2[ch] = 1
            else:
                count_arr2[ch] += 1
        
        for ch in count_arr1:
            if count_arr1[ch] == 1 and ch not in count_arr2:
                result.append(ch)
        
        for ch in count_arr2:
            if count_arr2[ch] == 1 and ch not in count_arr1:
                result.append(ch)
        
        return result
