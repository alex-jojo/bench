---
name: state-prediction-p02-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). Additionally, the **cell directly below** (if it exists) **flips**.
- **Stencil**: "down"
- **Neighbor Table** (for down neighbor):
  - (clicked=0, neighbor=0) → 1
  - (clicked=0, neighbor=1) → 0
  - (clicked=1, neighbor=0) → 0
  - (clicked=1, neighbor=1) → 0
- **Evidence**: Clicking F (g1) in the initial state (1) caused F to flip (1→0) and the cell below (I) to flip (1→0).

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Stencil**: "self"
- **Neighbor Table** (no neighbors): Not applicable.
- **Evidence**: Clicking E (g2) and C (g2) caused the clicked cell to flip without affecting neighbors.

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Stencil**: "self"
- **Neighbor Table** (no neighbors): Not applicable.
- **Evidence**: Clicking B (g3) and D (g3) caused the clicked cell to flip without affecting neighbors.

---

### **Application Procedure**
1. **For g1**:
   - Click the cell. If it is within the board, flip it and the cell directly below (if it exists).
   - Example: Clicking F (row 2, column 3) flips F and I (row 3, column 3).

2. **For g2 and g3**:
   - Click the cell. Flip it regardless of its original state (0→1 or 1→0).
   - Example: Clicking E (g2) flips E from 1→0; clicking D (g3) flips D from 0→1.

---

### **Unresolved Cases**
- **g1**: No evidence for cases where the clicked cell is in the bottom row (no cell below) or the clicked cell is 0.
- **g2 and g3**: No evidence for interactions with other glyphs or edge cases beyond the provided trajectory.

This skill is derived from the observed transitions in the trajectory, ensuring consistency with the problem's rules and constraints.
