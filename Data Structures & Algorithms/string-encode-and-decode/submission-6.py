class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        lengths = ",".join(str(len(s)) for s in strs)
        return lengths + "#" + "".join(strs)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        header, body = s.split("#", 1)
        res = []
        i = 0
        for length in header.split(","):
            length = int(length)
            res.append(body[i : i + length])
            i += length
        return res