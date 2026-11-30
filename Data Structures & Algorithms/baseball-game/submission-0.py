class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        for index, val in enumerate(operations):
            if val == "+":
                v = scores[-1] + scores[-2]
                scores.append(v)
            elif val == "C":
                scores.pop(-1)
            elif val == "D":
                d= scores[-1]*2
                scores.append(d)

            else:
                scores.append(int(val))
        return sum(scores)
        