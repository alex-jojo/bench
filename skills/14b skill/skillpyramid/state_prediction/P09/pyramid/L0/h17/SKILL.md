---
name: state-prediction-p09-h17
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### **Glyph g1: Flip Self and Right Neighbor**
- **Evidence**: 
  - Clicking D (g1) when it was 1 flipped D and E (right neighbor).
  - Clicking E (g1) when it was 0 flipped E and F (right neighbor).
  - Clicking D (g1) when it was 0 flipped D and E (right neighbor).
- **Rule**: 
  - When a cell with glyph **g1** is clicked, **flip the clicked cell and its right neighbor**, regardless of the clicked cell's original value (0 or 1).
- **Application**: 
  - For any g1 cell, flip the cell and its right neighbor simultaneously. If the right neighbor is out of bounds (e.g., column 3), only the clicked cell is flipped.

---

#### **Glyph g2: Conditional Neighbor Flips**
- **Evidence**: 
  - Clicking F (g2) when it was 0 flipped F (self), C (up neighbor), and E (left neighbor) **only if those neighbors were 0** (observed in step H17-2).
  - Clicking F (g2) when it was 0 again flipped only F (self) **if neighbors were 1** (observed in step H17-5).
  - Clicking C (g2) when it was 1 flipped C (self) and B (left neighbor) **only if B was 0** (observed in step H17-7).
- **Rule**: 
  - When a cell with glyph **g2** is clicked:
    - **Always flip the clicked cell**.
    - **If the clicked cell was 0**, also flip the **up and left neighbors** **only if they are 0**.
    - **If the clicked cell was 1**, also flip the **left neighbor** **only if it is 0**.
- **Application**: 
  - For any g2 cell, flip the cell. If the clicked cell was 0, check up and left neighbors: flip them if they are 0. If the clicked cell was 1, check left neighbor: flip it if it is 0. Boundary checks apply (e.g., no up neighbor for row 1).

---

#### **Glyph g3: Flip Self Only**
- **Evidence**: 
  - Clicking G (g3) when it was 0 flipped only G (self).
- **Rule**: 
  - When a cell with glyph **g3** is clicked, **flip the clicked cell** regardless of its original value (0 or 1).
- **Application**: 
  - For any g3 cell, flip the cell. No neighbor changes occur.

---

### **Unresolved Cases**
- **g2**: No observed data for g2 clicked on 1 with left neighbor 1. The rule assumes the left neighbor is flipped only if it is 0, but this is not tested.
- **g3**: Only one observed click (g3 on 0). No data for g3 clicked on 1. The rule assumes self-flip applies to both 0 and 1, but this is unverified.

### **Summary**
- **g1**: Always flip self and right neighbor.
- **g2**: Flip self; additional flips depend on clicked cell's value and neighbor values.
- **g3**: Always flip self.

This skill applies to any board with glyphs g1, g2, g3, using the same transition rules.
