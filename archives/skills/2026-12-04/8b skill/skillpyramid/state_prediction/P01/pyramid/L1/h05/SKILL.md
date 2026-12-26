---
name: state-prediction-p01-h05
description: |
  Skill for P01: Transition Rules for Glyphs g1, g2, g3 with cell toggle reuse
---

# Skill for P01: Transition Rules for Glyphs g1, g2, g3

## **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` toggles its value **only if** the cell was **0** before the click. If the cell was **1**, clicking it toggles **itself** and its **neighbors** (up, down, left, right).
- **Evidence**: 
  - **Step 2**: Clicking `H` (g1, value 0) toggles it to 1. No neighbors changed, suggesting the rule applies only to the cell itself when value is 0.
  - **Step 3**: Clicking `A` (g1, value 0) toggles it to 1. No neighbor changes, reinforcing the rule.
  - **Uncertainty**: The rule for `g1` when value is 1 (toggling itself and neighbors) is untested. No examples of `g1` being clicked when value is 1 are present in the data.

## **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` toggles its value **only if** the cell was **1** before the click. If the cell was **0**, clicking it toggles **itself** and its **neighbors**.
- **Evidence**: 
  - **Step 1**: Clicking `F` (g2, value 1) toggles it to 0. No neighbor changes, suggesting the rule applies only to the cell itself when value is 1.
  - **Step 4**: Clicking `F` (g2, value 0) toggles it to 1. No neighbor changes, reinforcing the rule.
  - **Uncertainty**: The rule for `g2` when value is 0 (toggling itself and neighbors) is untested. No examples of `g2` being clicked when value is 0 are present in the data.

## **Glyph g3**
- **Rule**: **Unconfirmed**. No clicks on `g3`-labeled cells (`B`, `C`, `D`) are present in the trajectory. The rules for `g3` cannot be inferred from the given data.

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** before the click:
   - **For g1**:
     - If value is **0**, [reuse skill: cell-toggle-rule | when: value is 0 | provides: toggle cell without neighbors].
     - If value is **1**, [reuse skill: cell-toggle-rule | when: value is 1 | provides: toggle cell without neighbors] and toggle **neighbors** (up, down, left, right).
   - **For g2**:
     - If value is **1**, [reuse skill: cell-toggle-rule | when: value is 1 | provides: toggle cell without neighbors].
     - If value is **0**, [reuse skill: cell-toggle-rule | when: value is 0 | provides: toggle cell without neighbors] and toggle **neighbors** (up, down, left, right).
   - **For g3**: **No rules are confirmed**; assume no effect or apply default behavior (e.g., toggle the cell).

---

## **Unresolved Cases**
- **g1 and g2 behavior when value is 1/0**: The rule for `g1` when value is 1 (toggling itself and neighbors) and `g2` when value is 0 (toggling itself and neighbors) are **untested** and require further observation.
- **g3**: No data is available to determine its transition rule. It may behave differently or follow the same pattern as other glyphs.
