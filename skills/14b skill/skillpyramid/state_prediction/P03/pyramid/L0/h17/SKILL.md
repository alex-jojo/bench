---
name: state-prediction-p03-h17
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Evidence**: 
- In trajectory H17, clicking B (g1) with value 0 caused F (row 2, column 3) to flip from 0 to 1. No other changes occurred.

**Rule**: 
- When a **g1** cell is clicked and its value is **0**, it flips the **down-right** neighbor (if it exists). If the neighbor is out of bounds, no change occurs. This is inferred from the single observed step where clicking B (g1, 0) caused F (down-right) to flip.

**Application**: 
- Identify the clicked g1 cell's value. If it is 0, check the down-right neighbor (row +1, column +1). If within bounds, flip its value. Do not affect other cells.

---

## Glyph g3
**Evidence**: 
- Clicking E (g3, 1) in step 2: E flipped to 0. No other changes.
- Clicking G (g3, 1) in step 3: G flipped to 0. No other changes.
- Clicking D (g3, 1) in step 4: D flipped to 0. No other changes.

**Rule**: 
- When a **g3** cell is clicked and its value is **1**, it flips to **0**. No other cells are affected. This pattern is consistent across all observed steps.

**Application**: 
- Clicking a **g3** cell with value **1** flips it to **0**. All other cells remain unchanged, regardless of their values or positions.

---

## Glyph g2
**Evidence**: 
- Clicking C (g2, 1) in step 1: C flipped to 0. No other changes.
- Clicking F (g2, 1) in step 5: F flipped to 0, and C (row 1, column 3), D (row 2, column 1), and E (row 2, column 2) also flipped. 
- Clicking F (g2, 1) in step 7: No changes occurred.

**Rule**: 
- When a **g2** cell is clicked and its value is **1**, it flips to **0**. However, the effect on neighbors is **inconsistent**. In step 1, no neighbors changed, but in step 5, C, D, and E flipped. This suggests the rule may depend on **neighbor positions** or **other unobserved conditions**. The step 7 result (no change) further complicates the pattern.

**Application**: 
- Clicking a **g2** cell with value **1** flips it to **0**. For neighbors, the rule is **uncertain** due to conflicting observations. Only the clicked cell is guaranteed to change, but additional effects may occur depending on untested conditions.

---

## Summary of Uncertainties
- **g2** rules are **incomplete** due to conflicting observations. The step 5 effect (flipping C, D, E) and step 7 (no change) suggest a dependency on unobserved factors (e.g., board state or neighbor values).
- **g1** has **limited evidence** (only one step), so the rule may not generalize to all cases.
- **g3** rules are **well-supported** by consistent observations.
