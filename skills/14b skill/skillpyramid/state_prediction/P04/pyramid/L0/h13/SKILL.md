---
name: state-prediction-p04-h13
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State Transition Rules for Glyphs g1, g2, and g3

#### **g1: Toggle the clicked cell**
- **Evidence**: 
  - Clicking G (g1, 0) in trajectory H13 step 3 toggled G from 0 to 1.
  - Clicking I (g1, 1) in trajectory H13 step 7 toggled I from 1 to 0.
- **Application**: When a cell with glyph g1 is clicked, its value is toggled (0→1 or 1→0). No neighboring cells are affected.

#### **g2: Toggle the clicked cell**
- **Evidence**: 
  - Clicking F (g2, 1) in trajectory H13 step 2 toggled F from 1 to 0.
  - Clicking F (g2, 0) in trajectory H13 step 6 toggled F from 0 to 1.
- **Application**: When a cell with glyph g2 is clicked, its value is toggled (0→1 or 1→0). No neighboring cells are affected.

#### **g3: Toggle the clicked cell and the cell to its left (if within bounds)**
- **Evidence**: 
  - Clicking E (g3, 1) in trajectory H13 step 1 toggled E (1→0) and D (1→0).
  - Clicking C (g3, 0) in trajectory H13 step 5 toggled C (0→1) and B (0→1).
  - **Uncertainty**: Clicking A (g3, 1) in trajectory H13 step 4 had no effect, conflicting with the pattern. This may indicate an edge case or an unobserved rule variation.
- **Application**: When a cell with glyph g3 is clicked:
  - If the cell is **1**, toggle itself and the cell to its left (if it exists).
  - If the cell is **0**, toggle itself and the cell to its left (if it exists).
  - **Unresolved**: The failure to toggle A (g3, 1) in step 4 suggests an untested edge case (leftmost column) or a potential error in the observed trajectory.

---

### Summary of Rules
- **g1** and **g2** always toggle the clicked cell independently.
- **g3** toggles the clicked cell and its immediate left neighbor, but the behavior at board boundaries (e.g., leftmost column) remains unconfirmed. The observed inconsistency with A (g3, 1) in trajectory H13 step 4 highlights this uncertainty.
