class Solution:
    identifier = "+"

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        encodeCount = 0
        for i in strs:
            encodeCount = len(i)
            encoded += (str(encodeCount) + self.identifier + i)
        return encoded

    def decode(self, s:  str) -> List[str]:
        decodedList = []
        i = 0
        j = 0
        idPos = 0
        digiLength = 0
        while i < len(s) - 1:
            if s[i].isdigit() == True:
                idPos = s.find("+", i)
                digiLength = abs(idPos - i)
                num = int(s[i:idPos])
                decodedList.append(s[(i+digiLength + 1):((i+digiLength + 1)+num)])
                i = i+digiLength+num+1
            else:
                i += 1
        return decodedList

    
            

            
