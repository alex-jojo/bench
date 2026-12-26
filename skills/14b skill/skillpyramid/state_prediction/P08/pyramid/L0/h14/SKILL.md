---
name: state-prediction-p08-h14
description: |
  Skill for Instance P08
---

### Skill for Instance P08

#### Glyph g1
**Evidence**: 
- Clicking E (g1, value 1) toggled it to 0 (H14, step 1).
- Clicking B (g1, value 0) toggled it to 1 (H14, step 6).
- Clicking I (g1, value 1) toggled it to 0 (H14, step 5).

**Rule**: 
When a cell with glyph **g1** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected in the observed steps. This applies regardless of the clicked cell’s original value.

---

#### Glyph g2
**Evidence**: 
- Clicking G (g2, value 1) toggled it to 0 (H14, step 2).
- Clicking C (g2, value 1) toggled it to 0 (H14, step 3).

**Rule**: 
When a cell with glyph **g2** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbor changes are observed in the trajectory. This applies regardless of the original value.

---

#### Glyph g3
**Evidence**: 
- Clicking F (g3, value 0) toggled it to 1 (H14, step 4).
- Clicking A (g3, value 0) toggled it to 1 (H14, step 7).

**Rule**: 
When a cell with glyph **g3** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbor changes are observed in the trajectory. This applies regardless of the original value.

---

### Application Procedure
To predict the board after a click:
1. Identify the glyph of the clicked cell.
2. Toggle the clicked cell’s value (0 → 1 or 1 → 0).
3. Leave all other cells unchanged, even if they are neighbors of the clicked cell.

**Unresolved Cases**: 
- The rules do not involve neighbor changes in the observed trajectory. The problem statement mentions that neighbor effects may depend on the clicked cell’s original value (0 or 1), but no such effects were observed in the provided data. Thus, the possibility of neighbor changes remains untested.
