class Solution:
    def largestOverlap(self, img1: list[list[int]], img2: list[list[int]]) -> int:
        n = len(img1)

        ones_img1 = [(r, c) for r in range(n) for c in range(n) if img1[r][c]]
        ones_img2 = [(r, c) for r in range(n) for c in range(n) if img2[r][c]]

        shifts = Counter()

        for r1, c1 in ones_img1:
            for r2, c2 in ones_img2:
                shifts[(r2 - r1, c2 - c1)] += 1
        
        return max(shifts.values(), default = 0)