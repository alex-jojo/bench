---
name: state-prediction-p11-h15
description: |
  Skill for Instance P11 with self-toggle reuse
---

# Skill for Instance P11

#### Glyph g1 Rules
- **Observations**: Clicking **g1** on a **1** (e.g., button F in trajectory H15) flips the clicked cell and the cell **below** it. When **g1** is clicked on a **0** (e.g., button G in H15), only the clicked cell is flipped.
- **Rule**: When a **g1** cell is clicked:
  - If the clicked cell is **1**, [reuse skill: cell-toggle-self | when: g1 clicked on 1 | provides: self toggle] and flip the **down** neighbor (if within bounds).
  - If the clicked cell is **0**, [reuse skill: cell-toggle-self | when: g1 clicked on 0 | provides: self toggle].
- **Evidence**: 
  - H15 Step 1: Clicking F (g1, value 1) flipped F and I.
  - H15 Step 4: Clicking G (g1, value 0) flipped only G.

#### Glyph g2 Rules
- **Observations**: Clicking **g2** (e.g., button C in H15) always flips **self** only, regardless of its value before the click.
- **Rule**: When a **g2** cell is clicked, [reuse skill: cell-toggle-self | when: g2 clicked | provides: self toggle].
- **Evidence**: 
  - H15 Step 2: Clicking C (g2, value 0) flipped only C.

#### Glyph g3 Rules
- **Observations**: Clicking **g3** (e.g., button A in H15) always flips **self** only, regardless of its value before the click.
- **Rule**: When a **g3** cell is clicked, [reuse skill: cell-toggle-self | when: g3 clicked | provides: self toggle].
- **Evidence**: 
  - H15 Step 3: Clicking A (g3, value 0) flipped only A.

#### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1**: 
     - If the clicked cell is **1**, [reuse skill: cell-toggle-self | when: g1 clicked on 1 | provides: self toggle] and flip the **down** neighbor (if within bounds). 
     - If **0**, [reuse skill: cell-toggle-self | when: g1 clicked on 0 | provides: self toggle].
   - For **g2** or **g3**: [reuse skill: cell-toggle-self | when: g2/g3 clicked | provides: self toggle].
4. **Update the board** simultaneously using the original state, ensuring boundary clipping and no chained clicks.

**Unresolved Cases**:
- No evidence for **g2** or **g3** when clicked on **1**. Rules assume same behavior as when clicked on **0**, but further data would be needed to confirm.
