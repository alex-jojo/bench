---
name: state-prediction-p03-h06
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1
- **Observations**: Clicking a g1 cell (e.g., button I in step 3) flips only the clicked cell, regardless of its original value (0 or 1). No neighbors are affected.
- **Rule**: When a g1 cell is clicked, it flips itself. No other cells are modified.
- **Supporting Evidence**: 
  - Step 3: Clicking I (g1, value 0) flips it to 1. No other changes.
- **Application**: Clicking any g1 cell toggles its value (0 ↔ 1) and leaves all other cells unchanged.

#### Glyph g2
- **Observations**: 
  - Clicking a g2 cell with value **1** (e.g., button F in step 1) flips itself and its **up** and **left** neighbors. 
  - Clicking a g2 cell with value **0** (e.g., button A in step 4) flips only itself.
  - **Conflict**: Clicking F (g2, value 1) in step 5 had no effect, contradicting the rule. This may indicate an edge case (e.g., boundary conditions) or an unobserved rule variation.
- **Rule**: 
  - If the clicked g2 cell is **1**, flip itself and its **up** and **left** neighbors. 
  - If the clicked g2 cell is **0**, flip only itself.
- **Supporting Evidence**: 
  - Step 1: Clicking F (g2, 1) flips F (1→0), C (1→0), and E (0→1).
  - Step 4: Clicking A (g2, 0) flips A (0→1) with no other changes.
- **Application**: When clicking a g2 cell, check its value. If 1, flip itself and up/left neighbors (clipping at boundaries). If 0, flip only itself.

#### Glyph g3
- **Observations**: Clicking a g3 cell (e.g., button E in step 2) flips only the clicked cell, regardless of its original value (0 or 1). No neighbors are affected.
- **Rule**: When a g3 cell is clicked, it flips itself. No other cells are modified.
- **Supporting Evidence**: 
  - Step 2: Clicking E (g3, 1) flips it to 0. No other changes.
- **Application**: Clicking any g3 cell toggles its value (0 ↔ 1) and leaves all other cells unchanged.

---

### Unresolved Cases
- **g2 Inconsistency**: Step 5 (clicking F, g2, value 1) produced no changes, conflicting with the observed rule. This may require further data or clarification on boundary conditions or additional rules not captured by the current trajectory.
- **Neighbor Rules for g2**: The rule for g2 when clicked with value 1 assumes flipping up and left neighbors, but this needs verification in other scenarios. The current evidence is limited to one successful and one conflicting case.
