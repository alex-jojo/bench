---
name: p10-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph-specific effects

### g1
- **Clicked as 0**: Toggle the clicked cell (0→1). No neighbor changes.
- **Clicked as 1**: Toggle the clicked cell (1→0). No neighbor changes.

### g2
- **Clicked as 0**: Toggle the clicked cell (0→1). No neighbor changes.
- **Clicked as 1**: Toggle the clicked cell (1→0). No neighbor changes.

### g3
- **Clicked as 0**: Toggle the clicked cell (0→1). If a left neighbor exists, toggle it (0→1).
- **Clicked as 1**: Toggle the clicked cell (1→0). No neighbor changes.

## Neighbor handling
- Neighbors are checked in the original board state before the click.
- Boundary cells (e.g., A, I) have no left/right neighbors where applicable.
- All changes are applied simultaneously using the original board state.

## Unresolved cases
- **g2 neighbor interactions**: H03 shows g2 (G) toggling right neighbor H when clicked as 0, conflicting with self-toggle rule. This remains unresolved.

