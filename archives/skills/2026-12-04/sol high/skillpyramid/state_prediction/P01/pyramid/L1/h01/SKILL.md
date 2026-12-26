---
name: state-prediction-p01-h01
description: |
  Predict one P01 click using H01’s provisional glyph-and-bit rules while keeping untested behavior explicit.
---

# P01 — H01 Provisional Click Rules

## Purpose
Use the H01 trajectory to predict a single click without treating its provisional rules as confirmed.

## When to Use
Use when predicting a click on the P01 board from H01 evidence.

## Inputs / Expected Context
The pre-click 3×3 binary board in `ABCDEFGHI` order, read left to right and top to bottom, and the clicked button.

## Workflow
Supply the H01 branch definitions below to the single-click executor.

[reuse skill: apply-single-click-rule | when: predicting one P01 click from H01 rules | provides: glyph-and-original-bit branch selection and simultaneous application to the original board with boundary clipping and no chained clicks]

### g1 — A, H, I
- **Clicked 0:** Predict setting only the clicked cell to `1`. H01 step 1, H: `111100001 → 111100011`. No in-bounds neighbor changed; any effect below H was clipped and remains untested.
- **Clicked 1:** Predict setting only the clicked cell to `0`. H01 step 2, A: `111100011 → 011100011`. No in-bounds neighbor changed; effects above or left of A remain untested. Neither step rules out neighbor effects on other starting patterns.

### g2 — E, F, G
- **Clicked 0:** Predict setting only the clicked cell to `1`. H01 step 3, E: `011100011 → 011110011`. All eight neighbors were in bounds and stayed unchanged, ruling out an unconditional flip of any neighbor for this branch. Conditional changes or writes matching existing bits could still fit.
- **Clicked 1:** Untested. Do not assume it mirrors the `0` branch.

### g3 — B, C, D
- **Clicked 1:** Predict setting the clicked cell to `0` and flipping its immediate left neighbor, if present. H01 step 4, D: `011110011 → 011010011` (only D changed; there was no left neighbor). H01 step 5, B: `011010011 → 101010011` (B became `0` and A became `1`). Step 5 rules out a self-only rule. Setting the left neighbor to `1` also fits because no click tested an in-bounds left neighbor already at `1`.
- **Clicked 0:** Untested. Do not assume the same neighbor effect.

## Verification
When replaying a recorded H01 step, compare the predicted board with its recorded after-state. Agreement confirms that the provisional rule fits that observation, not that the rule holds on untested boards.

## Constraints / Guardrails
Report an untested branch as undetermined. H01 earned terminal reward `1` because the board matched the goal after five clicks. There was no intermediate reward; the before-and-after boards are the evidence for individual transitions.

## Output
A provisional nine-bit board in `ABCDEFGHI` order, or an undetermined result if H01 does not supply the required branch.
