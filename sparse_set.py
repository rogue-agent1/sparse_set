#!/usr/bin/env python3
"""Sparse Set — O(1) insert, delete, lookup, and clear for bounded integers."""

class SparseSet:
    def __init__(self, capacity):
        self.capacity = capacity
        self.sparse = [0] * capacity
        self.dense = [0] * capacity
        self.size = 0
    def add(self, val):
        if val >= self.capacity or self.contains(val): return
        self.sparse[val] = self.size
        self.dense[self.size] = val
        self.size += 1
    def remove(self, val):
        if not self.contains(val): return
        idx = self.sparse[val]
        last = self.dense[self.size - 1]
        self.dense[idx] = last
        self.sparse[last] = idx
        self.size -= 1
    def contains(self, val):
        if val >= self.capacity: return False
        idx = self.sparse[val]
        return idx < self.size and self.dense[idx] == val
    def clear(self): self.size = 0
    def __iter__(self): return iter(self.dense[:self.size])
    def __len__(self): return self.size
    def __repr__(self): return f"SparseSet({list(self)})"

if __name__ == "__main__":
    s = SparseSet(100)
    for v in [5, 10, 3, 50, 7]: s.add(v)
    print(f"Set: {s}")
    s.remove(10); print(f"After remove 10: {s}")
    print(f"Contains 5: {s.contains(5)}, Contains 10: {s.contains(10)}")
    s.clear(); print(f"After clear: {s}")
