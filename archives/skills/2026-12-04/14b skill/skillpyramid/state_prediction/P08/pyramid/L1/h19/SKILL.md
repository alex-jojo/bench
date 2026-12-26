---
name: state-prediction-p08-h19
description: |
  Provisional Skill for Instance P08 with base toggle reuse
---

### Provisional Skill for Instance P08

#### **Glyph g3**
**Rule**: When a `g3` cell is clicked:
- [reuse skill: toggle-cell-value | when: any click | provides: base cell toggle]
- If the **original value was 0**, also toggle the cell **to the right** (if in bounds).

**Evidence**:
- **Trajectory H19, Step 2**: Clicking `A` (g3, value=0) toggled `A` (0→1) and `B` (1→0).
- **Trajectory H19, Step 4**: Clicking `A` (g3, value=1) toggled only `A` (1→0).
- **Trajectory H19, Step 1**: Clicking `F` (g3, value=1) toggled only `F` (1→0).

**Application**:
- Use the base toggle first. For original value=0, apply right-neighbor toggle using original board state.

---

#### **Glyph g2**
**Rule**: When a `g2` cell is clicked:
- [reuse skill: toggle-cell-value | when: any click | provides: base cell toggle]
- If the **original value was 1**, toggle **only itself**.
- If the **original value was 0**, behavior is **unknown** (no observed transitions).

**Evidence**:
- **Trajectory H19, Step 3**: Clicking `C` (g2, value=1) toggled only `C` (1→0).

**Unresolved Case**:
- No evidence for `g2` when clicked on a **0**. Could involve toggling neighbors, no change, or other behavior.

**Application**:
- Use base toggle first. For original value=1, no additional changes. For original value=0, behavior remains uncertain.

---

#### **Glyph g1**
**Rule**: **Unobserved** in this trajectory. No clicks on `g1` cells (B, E, H) were recorded.

**Unresolved Case**:
- No evidence to infer a transition rule. Could involve toggling itself, neighbors, or other patterns.

**Application**:
- [reuse skill: toggle-cell-value | when: any click | provides: base cell toggle]
- Cannot be determined from this data. Further observations are required to infer `g1` rules.

---

### Summary
- **g3** rules are **confirmed** with base toggle + right-neighbor toggle for original value=0.
- **g2** has **partial** evidence (only for value=1) with base toggle.
- **g1** is **untested** in this trajectory but uses base toggle as fallback.
