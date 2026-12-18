---
name: p11-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph-specific rules

### g1:
- **Clicked cell is 0**: Flip itself only. (e.g., P11/H12, P11/H14, P11/H16)
- **Clicked cell is 1**: Flip itself and the cell below (down neighbor). (e.g., P11/H07, P11/H15, P11/H20)

### g2:
- **Clicked cell is 0**: Flip itself and left/right neighbors (if they exist). (e.g., P11/H02, P11/H08, P11/H10)
- **Clicked cell is 1**: Flip itself only. (e.g., P11/H04, P11/H20, P11/H13)

### g3:
- **Clicked cell is 0**: Flip itself only. (e.g., P11/H01, P11/H04, P11/H12)
- **Clicked cell is 1**: Flip itself and the right neighbor (if it exists). (e.g., P11/H08, P11/H19, P11/H15)

## Boundary handling
- Neighbors outside the grid are ignored (e.g., no left neighbor for column 1, no right neighbor for column 3, no down neighbor for row 3).
- All changes are applied simultaneously using the original board state.

## Unresolved cases
- **g3 when clicked is 1**: Some traces (e.g., P11/H19) show inconsistent neighbor effects (e.g., A (g3, 1) flipping itself but not B). This may depend on additional conditions not fully observed.

