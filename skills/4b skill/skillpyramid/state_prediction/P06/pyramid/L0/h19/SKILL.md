---
name: state-prediction-p06-h19
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **No neighbors are affected**.
- **Evidence**: 
  - Clicking **F (g3)** changed F from 1 → 0 (no neighbors changed).
  - Clicking **B (g3)** changed B from 1 → 0 (no neighbors changed).
  - Clicking **D (g3)** changed D from 1 → 0 (no neighbors changed).
- **Applicability**: g3 cells flip independently of neighbors.

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **All neighbors** (up, down, left, right) are flipped based on their original values.
- **Evidence**:
  - Clicking **H (g2)**: H (0 → 1), G (0 → 1), I (0 → 1).
  - Clicking **C (g2)**: C (1 → 0), B (0 → 1), F (1 → 1).
  - Clicking **E (g1)**: No g2 action, but g2 rules are consistent with other steps.
- **Applicability**: g2 cells flip and affect all neighbors based on their original values.

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **Neighbors** (up, down, left, right) are flipped based on their original values **only if the neighbor's original value is 0**.
- **Evidence**:
  - Clicking **E (g1)**: E (1 → 0), F (0 → 1), H (1 → 0). B and D (0 → 0) remained unchanged, suggesting only neighbors with original value 0 are flipped.
- **Uncertainty**: This rule is less consistent with step 5 (E → 0), but aligns with the observed changes in F and H. Further steps may clarify.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's original value** (0 or 1).
3. **Apply the rule**:
   - **g3**: Flip the cell. No neighbors change.
   - **g2**: Flip the cell. Flip all neighbors based on their original values.
   - **g1**: Flip the cell. Flip neighbors with original value 0 to 1.
4. **Update the board** using the original state before the click.

### Supporting Evidence
- **g3**: Steps 1, 2, 4 show no neighbor changes.
- **g2**: Steps 3, 6 demonstrate neighbor flips based on original values.
- **g1**: Step 5 shows partial neighbor flips, suggesting conditional behavior.

### Unresolved Cases
- **g1**: The rule for g1 is not fully consistent with step 5. Further observations may refine it.
