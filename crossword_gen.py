#!/usr/bin/env python3
"""Crossword grid generator — zero deps."""
import random

class CrosswordGrid:
    def __init__(self, w=15, h=15):
        self.w, self.h = w, h
        self.grid = [['.']*w for _ in range(h)]
        self.words = []
    def can_place(self, word, r, c, dr, dc):
        for i, ch in enumerate(word):
            nr, nc = r+i*dr, c+i*dc
            if not (0<=nr<self.h and 0<=nc<self.w): return False
            cell = self.grid[nr][nc]
            if cell != '.' and cell != ch: return False
        return True
    def place(self, word, r, c, dr, dc):
        for i, ch in enumerate(word):
            self.grid[r+i*dr][c+i*dc] = ch
        self.words.append((word, r, c, "down" if dr else "across"))
    def try_place(self, word):
        positions = []
        for r in range(self.h):
            for c in range(self.w):
                for dr, dc in [(0,1),(1,0)]:
                    if self.can_place(word, r, c, dr, dc):
                        # Prefer intersections
                        score = sum(1 for i in range(len(word)) if self.grid[r+i*dr][c+i*dc] == word[i])
                        positions.append((score, r, c, dr, dc))
        if not positions: return False
        positions.sort(reverse=True)
        best = [p for p in positions if p[0] == positions[0][0]]
        _, r, c, dr, dc = random.choice(best)
        self.place(word, r, c, dr, dc); return True
    def __str__(self):
        return '\n'.join(' '.join(row) for row in self.grid)

def test():
    random.seed(42)
    cw = CrosswordGrid(10, 10)
    words = ["PYTHON", "CODING", "HASH", "TREE", "SORT"]
    placed = sum(1 for w in words if cw.try_place(w))
    assert placed >= 3, f"Only placed {placed} words"
    print(cw)
    print(f"\nPlaced {placed}/{len(words)} words: {[w[0] for w in cw.words]}")
    print("All tests passed!")

if __name__ == "__main__": test()
