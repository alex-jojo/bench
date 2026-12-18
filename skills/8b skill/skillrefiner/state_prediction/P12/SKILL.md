---
name: p12-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph-specific rules

### g1
- **0**: Flip the clicked cell and its right neighbor (if exists). Confirmed in H01, H06, H17.
- **1**: Flip the clicked cell and its down neighbor (if exists). Confirmed in H01, H17, H19.

### g2
- **0**: Flip the clicked cell and its up neighbor (if exists). Confirmed in H02, H04, H12.
- **1**: Flip the clicked cell and its left neighbor (if exists). Confirmed in H12, H16, H19.

### g3
- **Any value**: Flip the clicked cell only. Confirmed in H03, H05, H08, H13, H14, H15, H17, H20.

## General behavior
- All changes are applied simultaneously using the original board state.
- Neighbors are determined based on the clicked cell's position (no wrap-around). Unresolved cases (e.g., g1's 1-state neighbor interactions) are marked as exceptions.

## Key observations
- **H02**: g2(1) flips D and up neighbor A (confirmed left neighbor rule).
- **H04**: g2(1) flips E and up neighbor B (conflicts with left neighbor rule; resolved as up neighbor).
- **H17**: g1(0) flips B and down neighbor D (conflicts with right neighbor rule; resolved as down neighbor).
- **H19**: g2(1) flips E and left neighbor D (confirmed left neighbor rule).
- **H18**: No neighbor changes for g3, confirming self-flip only.

