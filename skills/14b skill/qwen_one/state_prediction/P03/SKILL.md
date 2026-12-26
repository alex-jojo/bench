

# State Transition Rules for Glyphs g1, g2, g3

## **Glyph g1**
- **Rule**: Clicking a `g1` cell flips the clicked cell only. Neighbors remain unchanged.
- **Evidence**: 
  - **H01**: Clicking I (g1) on 1 → I flips to 0. No changes to neighbors.
  - **H02**: Clicking B (g1) on 0 → B flips to 1. No changes to neighbors.
  - **H07**: Clicking H (g1) on 1 → H flips to 0. No changes to neighbors.
- **Applicability**: Applies to all clicks on `g1` cells regardless of their original value (0 or 1).

---

## **Glyph g2**
- **Rule**: Clicking a `g2` cell flips the clicked cell only. Neighbors remain unchanged.
- **Evidence**:
  - **H01**: Clicking C (g2) on 0 → C flips to 1. No changes to neighbors.
  - **H04**: Clicking A (g2) on 0 → A flips to 1. No changes to neighbors.
  - **H12**: Clicking F (g2) on 0 → F flips to 1. No changes to neighbors.
- **Applicability**: Applies to all clicks on `g2` cells regardless of their original value (0 or 1).

---

## **Glyph g3**
- **Rule**: **Uncertain**, but based on limited evidence:
  - **When clicked on 1**: Flips the clicked cell and the **right neighbor** (if it exists).
  - **When clicked on 0**: Flips the clicked cell and the **down neighbor** (if it exists).
- **Evidence**:
  - **H01**: Clicking E (g3) on 1 → E flips to 0, and right neighbor F flips to 0.
  - **H05**: Clicking G (g3) on 1 → G flips to 0, but right neighbor H (0) remains 0 (conflicting with the rule).
  - **H03**: Clicking D (g3) on 1 → D flips to 0, but no changes to neighbors.
  - **H07**: Clicking E (g3) on 1 → E flips to 0, but no changes to neighbors.
- **Uncertainty**: Inconsistent behavior observed. The only clear example (H01) suggests flipping the right neighbor when clicked on 1, but other instances show no neighbor changes. Further data is needed to confirm.

---

## **Application Procedure**
- **For g1 or g2**: Clicking a cell toggles its value (0 ↔ 1). No neighbor changes.
- **For g3**: 
  - If the clicked cell is **1**, flip it and its **right neighbor** (if within bounds).
  - If the clicked cell is **0**, flip it and its **down neighbor** (if within bounds).
  - **Note**: This rule is speculative due to inconsistent observations. Verify with additional examples.

---

**Unresolved Cases**: The rule for `g3` lacks sufficient evidence to confirm neighbor behavior. The observed behavior may vary based on position or other unaccounted factors.