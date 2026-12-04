---
name: state-prediction-p11-h03
description: |
  Provisional Skill for Instance P11
---

# Provisional Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking g1 buttons (B, G, F) toggles their cell's value:
  - Click G (1 → 0) in trajectory H03 step 1.
  - Click B (0 → 1) in step 2.
  - Click B (1 → 0) in step 7.
- No neighboring cells changed in these cases.

[reuse skill: cell-toggle | when: any g1 cell is clicked | provides: toggle clicked cell's value (0 ↔ 1)]

---

## Glyph g2
**Observations:**
- Clicking g2 buttons (C, D, E) toggles their cell's value:
  - Click D (1 → 0) in step 4.
  - Click C (1 → 0) in step 5.
  - Click E (1 → 0) in step 6.
  - Click C (0 → 1) in step 8.
- No neighboring cells changed in these cases.

[reuse skill: cell-toggle | when: any g2 cell is clicked | provides: toggle clicked cell's value (0 ↔ 1)]

---

## Glyph g3
**Observations:**
- Clicking g3 buttons (A, H, I) toggles their cell's value:
  - Click H (1 → 0) in step 3.
  - (No other g3 clicks in the trajectory; A and I were not clicked.)
- No neighboring cells changed in the observed case.

[reuse skill: cell-toggle | when: any g3 cell is clicked | provides: toggle clicked cell's value (0 ↔ 1)]

---

## Unresolved Cases
- **Boundary Effects:** No evidence of boundary clipping or neighbor modifications in this trajectory. The rules for g1, g2, and g3 do not involve neighbors, but this cannot be confirmed as the data does not test such scenarios.
- **State-Dependent Rules:** The problem states that clicking a 0 or 1 may have different effects for the same glyph. However, in this trajectory, all clicks on g1, g2, and g3 toggled the cell regardless of its initial state. This suggests that the rule is state-independent for these glyphs, but this conclusion is based on limited data. Further testing would be needed to confirm or refute this.

---

## Summary
All three glyphs (g1, g2, g3) appear to follow the same rule: clicking a cell toggles its value. This behavior is delegated to the lower-level `cell-toggle` skill, which inverts the clicked cell's value (0 ↔ 1) without affecting neighbors or triggering chained actions. The evidence rules out neighbor interactions in this case, but alternative explanations (e.g., state-dependent neighbor effects) remain untested.
