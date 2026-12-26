class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}

        for b in bulbs:
            if b not in d or d[b] == 0:
                d[b] = 1
            else:
                d[b] = 0

        return sorted([key for key in d if d[key] == 1])
