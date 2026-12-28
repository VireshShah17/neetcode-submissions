class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res = list()
        i = 0
        while i < len(s):
            _hash = s.find('#', i)
            length = int(s[i : _hash])
            res.append(s[_hash + 1 : _hash + length + 1])
            i = _hash + length + 1
        return res