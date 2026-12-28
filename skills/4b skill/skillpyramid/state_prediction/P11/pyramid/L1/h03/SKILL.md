---
name: state-prediction-p11-h03
description: |
  Skill Output
---

### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked, it **flips its value** (0 ↔ 1). Neighbors are **unchanged** if they were `1`. If a neighbor was `0`, it remains `0`.
- **Evidence**:
  - Clicking `G` (g1, value `1`) flips it to `0`, and neighbor `H` (value `1`) remains `1`.
  - Clicking `B` (g1, value `0`) flips it to `1`, and neighbors `A`, `C`, and `D` (all `1`) remain `1`.

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked, it **flips its value** (0 ↔ 1). Neighbors are **flipped** if they were `1` (become `0`) or `0` (become `1`).
- **Evidence**:
  - Clicking `D` (g2, value `1`) flips it to `0`, and neighbor `G` (value `0`) becomes `0` (unchanged), while neighbor `E` (value `1`) remains `1`.
  - Clicking `C` (g2, value `1`) flips it to `0`, and neighbor `F` (value `1`) becomes `0`.

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked, it **flips its value** (0 ↔ 1). Neighbors are **unchanged** if they were `1`. If a neighbor was `0`, it remains `0`.
- **Evidence**:
  - Clicking `H` (g3, value `1`) flips it to `0`, and neighbors `G` (value `0`) and `I` (value `1`) remain unchanged.

---

### **Application Procedure**

1. **Identify the clicked cell's glyph** and its current value (0 or 1).
2. [reuse skill: base-cell-flip | when: any glyph clicked | provides: flip clicked cell]
3. **Apply the rule for the glyph** to its neighbors:
   - For **g1** and **g3**: Neighbors are **unchanged** if they were `1`; if they were `0`, they remain `0`.
   - For **g2**: Neighbors are **flipped** (0 ↔ 1).
4. **Clip at board boundaries** and **ignore out-of-bounds neighbors**.
5. **Apply all changes simultaneously** using the original board state.

---

### **Unresolved Cases**
- The rule for **g2** is not fully confirmed due to inconsistent neighbor behavior in different steps. Further observations are needed to clarify whether the rule applies uniformly or depends on position.
