class Solution:
    def frequencySort(self, s: str) -> str:
       
        d = {}

        for ch in s:
            if ch in d:
                d[ch] += 1
            else:
                d[ch] = 1

        result = ""

        for ch in sorted(d, key=d.get, reverse=True):
            result += ch * d[ch]

        return result