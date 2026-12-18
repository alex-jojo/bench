---
name: p02-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Glyph-specific rules

#### g1:
- **When clicked as 0**: Flip the clicked cell (self). No neighbor changes.
- **When clicked as 1**: Flip the clicked cell (self) and the cell below (down neighbor). If at the bottom row, no down neighbor exists and only self is flipped.

#### g2:
- **Always**: Flip the clicked cell (self) regardless of its original state. No neighbor changes.

#### g3:
- **When clicked as 0**: Flip the clicked cell (self). No neighbor changes.
- **When clicked as 1**: Flip the clicked cell (self) and the cell to the right (right neighbor). If at the rightmost column, no right neighbor exists and only self is flipped.

### General behavior
- All changes are applied simultaneously using the original board state.
- Boundary conditions (edges of the board) are respected, with no neighbor interactions beyond the board.
- Unresolved cases: g1's 0→1 neighbor interactions (e.g., non-down neighbors), g2's edge-case full-reset behavior (H14), and g3's potential non-right neighbor effects (e.g., diagonal).

## Key observations
- **g1 self-flip confirmed**: P02/H04 (A→1), P02/H08 (F→1→0), P02/H18 (F→1→0).
- **g1 down-neighbor flip confirmed**: P02/H11 (A→D), P02/H18 (F→I), P02/H19 (A→D).
- **g2 self-flip confirmed**: P02/H04 (E→1), P02/H05 (D→1), P02/H11 (D→0→1), P02/H13 (E→0→1).
- **g3 self-flip confirmed**: P02/H01 (G→0→1), P02/H04 (G→1→0), P02/H18 (B→0→1, B→1→0).
- **g3 right-neighbor flip confirmed**: P02/H11 (B→C), P02/H13 (G→H), P02/H18 (B→C, G→H).

