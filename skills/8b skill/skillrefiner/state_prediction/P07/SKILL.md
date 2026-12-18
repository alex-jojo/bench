---
name: p07-next-state
description: Predict the complete state after one action.
---
# Transition Rules

## Glyph-specific Effects

### g1
- **Toggle the clicked cell** (0→1/1→0). No neighbor changes. 
  - *Support*: H02, H04, H06, H08, H09, H10, H11, H17, H19 show g1 cells flip themselves without affecting neighbors.

### g2
- **Toggle the clicked cell** (0→1/1→0). If the cell was 1, **toggle the right neighbor**. 
  - *Support*: H06 (A→0, B→0), H09 (H→0, I→0), H10 (H→0), H17 (F→0, I→0). 
  - *Unresolved*: H02, H04, H08, H09, H11, H19 show g2 cells flipping themselves without neighbor changes when 0.

### g3
- **Toggle the clicked cell** (0→1/1→0). 
  - If the cell was **1**, **toggle the left neighbor** (if exists). 
  - If the cell was **0**, **toggle the right neighbor** (if exists). 
  - *Support*: H06 (E→0, D→1), H14 (B→0, A→1), H15 (E→0, D→1), H17 (E→0, D→1). 
  - *Unresolved*: H15 (D→0, no neighbor changes) and H14 (E→1, D→1) suggest edge cases where neighbor toggles may not occur.

## General Rules
- **Simultaneous updates**: All changes apply to the original board state. 
- **Boundary clipping**: Neighbors outside the grid are ignored. 
- **No chaining**: Clicks do not trigger cascading effects. 
- **Unresolved cases**: g3's neighbor behavior depends on pre-click state and position (e.g., corner cells lack neighbors).