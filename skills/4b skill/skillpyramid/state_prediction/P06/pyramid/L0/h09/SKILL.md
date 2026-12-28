---
name: state-prediction-p06-h09
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, and g3
---

### Skill: Board Transition Rules for Glyphs g1, g2, and g3

#### **Rules for g1**
- **Action**: Clicking a cell with glyph `g1` flips its value (0 → 1, 1 → 0).
- **Neighbors**: No neighbors are affected. The stencil is "self".
- **Evidence**: 
  - Clicking **I** (g1, 0) → flips to 1 (state: `011000001`).
  - Clicking **G** (g1, 0) → flips to 1 (state: `001101111`).
  - Clicking **I** again (g1, 1) → flips to 0 (state: `110101110`).

#### **Rules for g2**
- **Action**: Clicking a cell with glyph `g2` flips its value (0 → 1, 1 → 0).
- **Neighbors**: No neighbors are affected. The stencil is "self".
- **Evidence**:
  - Clicking **A** (g2, 0) → flips to 1 (state: `110101111`).
  - Clicking **C** (g2, 1) → flips to 0 (state: `010101111`).

#### **Rules for g3**
- **Action**: Clicking a cell with glyph `g3` flips its value (0 → 1, 1 → 0).
- **Neighbors**: No neighbors are affected. The stencil is "self".
- **Evidence**:
  - Clicking **D** (g3, 0) → flips to 1 (state: `011100001`).
  - Clicking **F** (g3, 0) → flips to 1 (state: `011101001`).
  - Clicking **B** (g3, 1) → flips to 0 (state: `001101001`).

---

### **Application Procedure**
1. **Click a cell** with glyph `g1`, `g2`, or `g3`.
2. **Flip the clicked cell** (0 → 1, 1 → 0).
3. **No neighbors** are affected. The stencil is "self" (no neighbors).
4. **Repeat** for subsequent clicks, applying the same rule to each glyph.

---

### **Unresolved Cases**
- **Neighbor Effects**: No evidence in the trajectory suggests that clicking a glyph affects neighboring cells. The rules are based solely on the clicked cell's state.
- **Boundary Behavior**: The rules apply to all cells, including corners (e.g., I, A, G), which have no neighbors, consistent with the "self" stencil.
