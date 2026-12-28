---
name: state-prediction-p06-h20
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3
---

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (clicked cell: g1)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **Right neighbor** (e.g., F) and **down neighbor** (e.g., H) are updated based on their original value:
    - If the neighbor was **0**, it becomes **1**.
    - If the neighbor was **1**, it becomes **0**.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **Right neighbor** and **down neighbor** are updated similarly to above.

**Supporting Evidence**:
- **Step 1**: Clicking E (g1, value 1) flips E to 0, F (right) from 1→0, and H (down) from 0→1.
- **Step 5**: Clicking G (g1, value 0) flips G to 1, and H (right) from 0→1.

---

#### **Glyph g2 (clicked cell: g2)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **Left neighbor** (e.g., G) and **up neighbor** (e.g., E) are updated based on their original value:
    - If the neighbor was **0**, it becomes **1**.
    - If the neighbor was **1**, it becomes **0**.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **No neighbors** are affected.

**Supporting Evidence**:
- **Step 3**: Clicking H (g2, value 1) flips H to 0, G (left) from 1→0, and E (up) from 0→1.
- **Step 4**: Clicking A (g2, value 0) flips A to 1, with no neighbor changes.

---

#### **Glyph g3 (clicked cell: g3)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **No neighbors** are affected.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **No neighbors** are affected.

**Supporting Evidence**:
- **Step 2**: Clicking D (g3, value 1) flips D to 0, with no neighbor changes.

---

### Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1**: Flip the clicked cell, then update right and down neighbors based on their original values.
   - For **g2**: Flip the clicked cell, then update left and up neighbors based on their original values.
   - For **g3**: Flip the clicked cell, with no neighbor changes.
4. **Simultaneously apply all changes** using the original board state before the click.

### Unresolved Cases
- The rules for **g1** when the clicked cell is 0 and neighbors are 1 (e.g., right neighbor = 1) are not explicitly tested in the provided trajectory.
- The behavior of **g2** when the clicked cell is 0 and neighbors are 1 is untested.
