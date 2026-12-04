---
name: state-prediction-p11-h15
description: |
  Skill for Instance P11
---

# Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking button **F** (g1) when it was **1** changed it to **0** (step H15).
- Clicking button **G** (g1) when it was **0** changed it to **1** (step H15).
- No neighboring cells changed in either case.

**Inferred Rule:**
[reuse skill: cell-toggle | when: any cell click | provides: toggle cell value]

**Application:**
- When a **g1** button is clicked, its value is flipped (0 → 1 or 1 → 0) via the cell-toggle operation.
- No other cells are affected by this action.

---

## Glyph g2
**Observations:**
- Clicking button **C** (g2) when it was **0** changed it to **1** (step H15).
- No neighboring cells changed.

**Inferred Rule:**
[reuse skill: cell-toggle | when: any cell click | provides: toggle cell value]

**Application:**
- When a **g2** button is clicked, its value is flipped (0 → 1 or 1 → 0) via the cell-toggle operation.
- No other cells are affected by this action.

---

## Glyph g3
**Observations:**
- Clicking button **A** (g3) when it was **0** changed it to **1** (step H15).
- No neighboring cells changed.

**Inferred Rule:**
[reuse skill: cell-toggle | when: any cell click | provides: toggle cell value]

**Application:**
- When a **g3** button is clicked, its value is flipped (0 → 1 or 1 → 0) via the cell-toggle operation.
- No other cells are affected by this action.

---

## Summary
All three glyphs (**g1**, **g2**, **g3**) share the same transition rule: **clicking a button toggles its own value** (0 ↔ 1). Neighboring cells are unaffected. This rule is consistent with all observed transitions in the trajectory.

**Unresolved Cases:**
- The note about differing effects for clicking **0** vs. **1** on the same glyph is not supported by the given data. No evidence of neighboring cell changes exists in this trajectory. Alternative explanations (e.g., no effect on neighbors) are consistent with the observations.
