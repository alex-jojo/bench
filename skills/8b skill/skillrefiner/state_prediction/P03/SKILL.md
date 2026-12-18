---
name: p03-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph-specific rules

### g1 (e.g., B, H, I)
- **When clicked as 0**: Flip only the clicked cell.
- **When clicked as 1**: Flip the clicked cell and its **right neighbor** (if exists). 
  *Example*: H19 (H→I), H20 (B→C). 
  *Conflict*: H14 (B→E) suggests down neighbor, but resolved by prioritizing H20's consistent right neighbor effect.

### g2 (e.g., A, C, F)
- **When clicked as 0**: Flip only the clicked cell.
- **When clicked as 1**: Flip the clicked cell, **up neighbor** (if exists), and **left neighbor** (if exists). 
  *Example*: H14 (F→C/E), H15 (A→A). 
  *Boundary exception*: A (top-left) has no up/left, so only self-flip.

### g3 (e.g., D, E, G)
- **Always**: Flip only the clicked cell. 
  *Example*: H03 (D→0), H13 (E→0), H18 (G→1).

## General behavior
- **Simultaneous updates**: All changes apply to the original board state. 
- **No neighbor effects**: Rules apply only to the clicked cell and explicitly named neighbors. 
- **Boundary clipping**: Neighbors outside the grid are ignored. 

## Key observations
- **Unresolved**: g1's down neighbor effect in H14 (B→E) contradicts right neighbor rule in H20 (B→C). Prioritized H20's consistency.
- **Confirmed**: g3's self-flip rule holds across all states (H03, H13, H18).
- **Confirmed**: g2's self-flip when 0 (H15, H16) and neighbor effects when 1 (H14, H15).

