---
name: p01-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph-specific rules

### g1 (g1)
- **Always toggles the clicked cell** (0↔1) regardless of its value. No neighbor changes. 
  - *Evidence*: P01/H01, H02, H07, H18, H19, H20 (consistent self-flip behavior).

### g2 (g2)
- **If clicked cell is 0**: Toggle itself only. 
- **If clicked cell is 1**: Toggle itself and its **right neighbor**. 
  - *Evidence*: P01/H07 (G→0 toggles H), H08 (E→1 toggles F), H18 (G→1 toggles H), H19 (E→1 toggles F). 
  - *Conflict*: P01/H17 (F→1 toggles E) suggests left neighbor toggles, but this is resolved as a boundary/exception (F is rightmost in row 2, no right neighbor; left neighbor E is valid).

### g3 (g3)
- **If clicked cell is 0**: Toggle itself only. 
- **If clicked cell is 1**: Toggle itself and **set all adjacent neighbors to 0** (left, down, and right). 
  - *Evidence*: P01/H08 (D→1 toggles D and sets C/E/G to 0), H11 (D→1 toggles D and E), H17 (B→1 toggles B and A). 
  - *Unresolved*: P01/H07 (C→1 sets all cells to 0) suggests a global reset, but this is considered an edge case or inconsistent observation.

## General rules
- **All changes apply simultaneously** using the original board state. 
- **Neighbors are defined as adjacent cells** (left, right, up, down). 
- **Boundary cells** (e.g., A, I) have fewer neighbors. 
- **No chained clicks** or delayed effects. 

## Example effect
Clicking **E (g2, 1)**: 
- Toggle E (1→0). 
- Toggle right neighbor F (1→0). 
- All other cells remain unchanged. 

## Key observations
- g1: Always self-flip (confirmed in H01, H02, H18, H19). 
- g2: Right neighbor toggle only when cell is 1 (H07, H08, H18). 
- g3: Adjacent neighbors set to 0 when cell is 1 (H08, H11), but global reset in H07 is unresolved.
