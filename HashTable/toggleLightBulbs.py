class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}

        for b in bulbs:
            if b not in d or d[b] == 0:
                d[b] = 1
            else:
                d[b] = 0

        return sorted([key for key in d if d[key] == 1])

    def toggleLightBulbs2(self, bulbs: list[int]) -> list[int]:
        d = {}

        for b in bulbs:
            d[b] = d.get(b, 0) + 1

        return sorted([key for key in d if d[key] % 2 == 1])

    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        active = set()

        for b in bulbs:
            if b in active:
                active.remove(b)
            else:
                active.add(b)

        return sorted(active)

    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}

        for b in bulbs:
            d[b] = d.get(b, 0) ^ 1

        # Cannote eliminate the sorting cost because the output must be sorted
        return sorted(k for k, v in d.items() if v)
