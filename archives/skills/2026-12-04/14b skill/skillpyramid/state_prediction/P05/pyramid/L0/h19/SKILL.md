---
name: state-prediction-p05-h19
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1
**Rule:** Clicking a g1 cell toggles itself and the cell directly below (same column, row+1) **regardless of its value (0 or 1)**.

**Supporting Evidence:**
- **Step 2:** Clicking F (g1, value 0) toggles F (row 2, column 3) and I (row 3, column 3).
- **Step 4:** Clicking B (g1, value 1) toggles B (row 1, column 2) and E (row 2, column 2).
- **Step 7:** Clicking F (g1, value 1) toggles F (row 2, column 3) and I (row 3, column 3).

**Application:** When clicking a g1 cell, toggle the cell itself and the cell directly below it (if within bounds).

---

## Glyph g2
**Rule:** Clicking a g2 cell toggles **itself** if its value is **0**. If its value is **1**, the rule is **uncertain** due to conflicting observations:
- **Step 5:** Clicking C (g2, value 1) toggles A (row 1, column 1).
- **Step 8:** Clicking C (g2, value 1) toggles C itself (no change to A).

**Supporting Evidence:**
- **Step 1:** Clicking G (g2, value 0) toggles G (row 3, column 1).
- **Step 6:** Clicking A (g2, value 0) toggles A (row 1, column 1).

**Unresolved Case:** Clicking a g2 cell with value 1 may toggle either itself or the mirrored cell in the same row (e.g., column 1 ↔ column 3 in row 1/3). This requires further data to confirm.

**Application:** When clicking a g2 cell:
- If it is **0**, toggle itself.
- If it is **1**, the effect is **uncertain**—toggle itself or the mirrored cell in the same row (e.g., A ↔ C for row 1, G ↔ I for row 3).

---

## Glyph g3
**Rule:** Clicking a g3 cell toggles **itself** **regardless of its value (0 or 1)**.

**Supporting Evidence:**
- **Step 3:** Clicking I (g3, value 1) toggles I (row 3, column 3).

**Unresolved Case:** No observation of clicking a g3 cell with value 0. The rule for value 0 is **unconfirmed**.

**Application:** When clicking a g3 cell, toggle itself (no neighbor changes).

---

## Summary of Unresolved Cases
- **g2 (1):** Uncertain whether clicking a g1 toggles itself or the mirrored cell in the same row.
- **g3 (0):** No observed behavior; rule for value 0 is unconfirmed.

**Note:** This skill is based on the provided trajectory and does not assume behavior beyond the observed data.
