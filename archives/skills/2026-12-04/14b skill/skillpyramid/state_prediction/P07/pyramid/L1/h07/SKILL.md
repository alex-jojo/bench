---
name: state-prediction-p07-h07
description: |
  Provisional Skill for Instance P07
---

# Provisional Skill for Instance P07

## Glyph g1
**Observations:**
- Clicking a **0** cell with glyph g1 toggles **only itself**.
  - Example: Step 3 (click I, which was 0) → I toggled from 0 to 1.
  - Example: Step 5 (click G, which was 0) → G toggled from 0 to 1.

**Unresolved Cases:**
- No evidence exists for clicking a **1** cell with glyph g1. The effect remains unknown.

**Application:**
- If a g1 cell is 0, clicking it triggers [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle self]. If it is 1, the rule is untested.

---

## Glyph g2
**Observations:**
- Clicking a **0** cell with glyph g2 toggles **only itself**.
  - Example: Step 1 (click F, which was 0) → F toggled from 0 to 1.

**Unresolved Cases:**
- No evidence exists for clicking a **1** cell with glyph g2. The effect remains unknown.

**Application:**
- If a g2 cell is 0, clicking it triggers [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle self]. If it is 1, the rule is untested.

---

## Glyph g3
**Observations:**
- Clicking a **g3** cell (regardless of its value, 0 or 1) toggles **itself and its left neighbor** (if the left neighbor exists).
  - Example: Step 2 (click B, which was 1) → B and its left neighbor A toggled.
  - Example: Step 4 (click E, which was 0) → E and its left neighbor D toggled.

**Unresolved Cases:**
- Clicking a g3 cell in **column 1** (no left neighbor) is untested. The rule may still apply (no change), but this has not been observed.

**Application:**
- Click a g3 cell → toggle itself and its left neighbor (if within bounds). This applies to both 0 and 1 states.

---

## Summary
- **g1** and **g2** now delegate self-toggle to [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle self] when the cell is 0. Their behavior on **1** states remains untested.
- **g3** retains its original rule for all clicks (0 or 1): toggle self and left neighbor (if exists).
- Boundary cases (e.g., column 1 for g3) and unobserved states (g1/g2 on 1) remain untested.
