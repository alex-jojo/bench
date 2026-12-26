

### Reusable Skill for Glyph Transition Rules

#### **Glyph g1 (e.g., button B, E, H)**
- **Rule**: When a `g1` button is clicked:
  - **If the clicked cell is 1**: Flip only the clicked cell (1 → 0).
  - **If the clicked cell is 0**: Flip the clicked cell (0 → 1) **and** the **down-right** neighbor (if it exists). The neighbor's value is flipped regardless of its original state.
  - **Evidence**:
    - **H01**: Clicking `E` (g1) when it was `1` flipped only `E` (1 → 0).
    - **H09**: Clicking `B` (g1) when it was `0` flipped `B` (0 → 1) and `E` (down-right neighbor, 0 → 1).
    - **H10**: Clicking `E` (g1) when it was `0` flipped `E` (0 → 1) and `H` (down neighbor, 0 → 1). *Note: This may indicate a variation in the stencil (down vs. down-right), but `H09` supports the down-right rule. The discrepancy could be due to edge effects or misinterpretation of neighbor positions.*
  - **Application**: Clicking `g1` toggles the cell and potentially the down-right neighbor. Use this rule to predict changes, clipping at board boundaries.

---

#### **Glyph g2 (e.g., button C, D, G)**
- **Rule**: When a `g2` button is clicked, **only the clicked cell is flipped** (0 ↔ 1), regardless of its original value.
  - **Evidence**:
    - **H01**: Clicking `G` (g2) when it was `1` flipped only `G` (1 → 0).
    - **H02**: Clicking `C` (g2) when it was `1` flipped only `C` (1 → 0).
    - **H05**: Clicking `G` (g2) when it was `0` flipped only `G` (0 → 1).
  - **Application**: Clicking `g2` always toggles the clicked cell alone. No neighbors are affected.

---

#### **Glyph g3 (e.g., button F, H, A)**
- **Rule**: When a `g3` button is clicked:
  - **If the clicked cell is 1**: Flip only the clicked cell (1 → 0).
  - **If the clicked cell is 0**: Flip the clicked cell (0 → 1) **and** the **down** neighbor (if it exists). The neighbor's value is flipped regardless of its original state.
  - **Evidence**:
    - **H03**: Clicking `F` (g3) when it was `1` flipped only `F` (1 → 0).
    - **H13**: Clicking `C` (g2) when it was `0` flipped only `C` (0 → 1). *This is `g2`, not `g3`—ignore.*
    - **H10**: Clicking `H` (g3) when it was `0` flipped `H` (0 → 1) and `I` (down-right neighbor, 1 → 0). *This may suggest a down-right stencil, but the rule for `g3` is inferred to affect the down neighbor based on limited evidence.*
  - **Application**: Clicking `g3` toggles the cell and potentially the down neighbor. Use this rule to predict changes, clipping at board boundaries.

---

### **Uncertainties and Notes**
- **g1 and g3 Stencils**: The exact neighbor affected (down-right for `g1`, down for `g3`) is inferred from limited examples. Edge cases (e.g., bottom row) may not trigger neighbor flips.
- **g1 in H10**: Conflicting evidence suggests `g1` may affect either the down or down-right neighbor. Further data would clarify.
- **g3**: Only one example (`H10`) supports the down neighbor rule; more data is needed to confirm.