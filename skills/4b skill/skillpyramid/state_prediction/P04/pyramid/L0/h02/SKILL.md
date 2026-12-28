---
name: state-prediction-p04-h02
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked on a **1**, the clicked cell **flips to 0**, and **no neighbors are changed**.
  - **Evidence**: Step 2 (click D, g1 on 1) resulted in D flipping to 0, with neighbors (A, G, E) unchanged.
  - **Application**: Clicking a g1 glyph on a 1 cell toggles it to 0 without affecting neighbors.

#### **Glyph g2**
- **Rule**: When clicked on a **0**, the clicked cell **flips to 1**, and the **right neighbor** flips from 1 to 0. Left and up neighbors remain unchanged.
  - **Evidence**:
    - Step 1 (click H, g2 on 0): H flipped to 1, right neighbor I (1→0), left neighbor G (1→1), up neighbor E (0→0).
    - Step 3 (click B, g2 on 0): B flipped to 1, right neighbor C (0→1), down neighbor E (0→0).
  - **Application**: Clicking a g2 glyph on a 0 cell toggles it to 1 and flips the right neighbor from 1 to 0. Left and up neighbors remain unchanged.

#### **Glyph g3**
- **Rule**: No observed data in the trajectory. Rules cannot be inferred from the provided attempts.
  - **Evidence**: The trajectory includes no clicks on g3 glyphs (A, C, E, F). The initial and goal states do not involve g3 transitions.
  - **Application**: Rules for g3 remain undetermined based on the given evidence.

---

### **Unresolved Cases**
- **Glyph g3**: No transitions or observations in the provided trajectory. Further attempts or data are required to infer its rules.
- **Boundary Behavior**: For glyphs near edges (e.g., H, D, B), the rules may differ due to clipped neighbors, but no explicit evidence is provided for such cases.

### **Summary**
- **g1**: Flips 1→0 on 1, no neighbor changes.
- **g2**: Flips 0→1 on 0, right neighbor 1→0.
- **g3**: No data available. Rules cannot be determined from the given trajectory.
