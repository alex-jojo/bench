---
name: p08-next-state
description: Predict the complete state after one action.
---
# Transition Rules

## Glyph-specific Rules

### g1 (Clicks on 0)
- **Toggle self** and the cell **below** (if within bounds). Example: Clicking B (0) toggles B and E.
- **Boundary case**: If no cell below (e.g., E, H), only toggle self.

### g1 (Clicks on 1)
- **Toggle self** and the cell **above** (if within bounds). Example: Clicking E (1) toggles E and D.
- **Boundary case**: If no cell above (e.g., D, G), only toggle self.

### g2
- **Always toggle self** and the cell **below** (if within bounds). Example: Clicking D (0) toggles D and G. If at bottom row (e.g., G), only toggle self.

### g3 (Clicks on 0)
- **Toggle self** and the cell **right** (if within bounds). Example: Clicking A (0) toggles A and B. If at rightmost column (e.g., I), only toggle self.

### g3 (Clicks on 1)
- **Only toggle self**. Example: Clicking H (1) toggles H only.

## General Behavior
- **Simultaneous updates**: All changes are based on the original board state before the click.
- **Boundary clipping**: Neighbors outside the grid are ignored.
- **No chained clicks**: Only the clicked cell and its neighbors are modified; other cells remain unchanged.

## Key Observations
- **Conflicts resolved**: g1 toggles self and below/above based on value; g2 toggles self and below; g3 toggles self and right (0) or self (1).
- **Unresolved edge cases**: g1/g3 behavior at grid edges (e.g., I for g3) and conflicting neighbor rules in H11/H12.
