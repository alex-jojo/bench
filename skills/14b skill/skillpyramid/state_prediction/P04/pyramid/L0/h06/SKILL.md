---
name: state-prediction-p04-h06
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### **Glyph g1**
- **Observations**: 
  - Clicking D (g1) in initial state `010101101` (D=1) flips D to 0, with no neighbor changes.
  - Clicking D again later (value 0) flips it back to 1.
- **Rule**: When a **g1** cell is clicked, it **flips its own value** (0→1 or 1→0) **regardless of its original state**. No neighbors are affected.
- **Application**: Toggle the clicked cell's value.

#### **Glyph g2**
- **Observations**: 
  - Clicking F (g2) in state `010001101` (F=1) flips F to 0.
  - Clicking H (g2) in state `010000110` (H=0) flips H to 1.
- **Rule**: When a **g2** cell is clicked, it **flips its own value** (0→1 or 1→0) **regardless of its original state**. No neighbors are affected.
- **Application**: Toggle the clicked cell's value.

#### **Glyph g3**
- **Observations**: 
  - Clicking A (g3) in state `001000111` (A=0) flips A to 1.
- **Rule**: When a **g3** cell is clicked, it **flips its own value** (0→1 or 1→0) **regardless of its original state**. No neighbors are affected.
- **Application**: Toggle the clicked cell's value.

---

### **Summary**
- **All glyphs (g1, g2, g3)** follow the same rule: clicking a cell **toggles its own value**. No neighboring cells are affected. This applies **regardless of the original value** (0 or 1) of the clicked cell.
- **Unresolved Cases**: The trajectory does not include examples where clicking a cell affects neighbors. The rules are inferred solely from observed toggles of the clicked cell. No evidence supports neighbor interactions for any glyph in this instance.
