---
name: state-prediction-p01-h02
description: |
  Predict P01 single-click transitions from H02’s observed glyph-and-bit branches, leaving the unobserved branch undetermined.
---

# P01 — H02 Provisional State Prediction

## Purpose
Use H02’s before-and-after board observations to make provisional predictions for one click.

## When to Use
Use when H02 is the evidence for predicting the effect of a click on a P01 board.

## Inputs / Expected Context
- A pre-click 3×3 binary board in `ABCDEFGHI` order, read left to right and top to bottom.
- The clicked button. P01 glyphs are `g1` at A, H, I; `g2` at E, F, G; and `g3` at B, C, D.

## Workflow
Use the following provisional branches. For every observed glyph/bit pair, flipping only the clicked cell is the simplest prediction consistent with H02.

### g1 — A, H, I
For either starting bit, provisionally flip only the clicked cell.

- Step 1, H starting at `1`: `001110011 → 001110001`. Only H changed.
- Step 2, A starting at `0`: `001110001 → 101110001`. Only A changed.
- Step 6, A starting at `1`: `111011001 → 011011001`. Only A changed.

For the `1` branch, both observed east neighbors were `1` and stayed `1`. This rules out an unconditional east-neighbor flip, but not setting that neighbor to `1`. For the `0` branch, the only example was at A, where north and west targets would be clipped.

### g2 — E, F, G
For a starting `0`, provisionally flip only the clicked cell. For a starting `1`, report the result as undetermined: even the clicked cell’s outcome is unknown.

- Step 5, F starting at `0`: `111010001 → 111011001`. Only F changed.
- Step 7, G starting at `0`: `011011001 → 011011101`. Only G changed.

The north neighbor stayed `1` at F and `0` at G. Neither an unconditional flip nor a fixed-value write to the north neighbor fits both observations. A conditional effect in an untested configuration remains possible.

### g3 — B, C, D
For either starting bit, provisionally flip only the clicked cell.

- Step 3, B starting at `0`: `101110001 → 111110001`. Only B changed.
- Step 4, D starting at `1`: `111110001 → 111010001`. Only D changed.

The south neighbor stayed `1` at B and `0` at D. An unconditional south-neighbor flip is ruled out, but branch-specific writes would also fit: set south to `1` on a `0` click and to `0` on a `1` click.

### Apply the prediction
Pass the pre-click board, clicked button, glyph, and provisional branches to the executor.

[reuse skill: apply-single-click-rule | when: applying H02’s provisional rules to one click | provides: original-bit branch selection and simultaneous boundary-clipped updates]

## Verification
The provisional rules must reproduce all seven H02 before-and-after comparisons. H02 earned terminal reward `1` because its final board matched the goal; the board comparisons, not the reward, support the transition predictions.

## Constraints / Guardrails
An unchanged neighbor may have been assigned the value it already held. Do not treat the clicked-cell-only predictions as confirmed on untested boards or fill in the unknown `g2` branch. The goal and remaining click budget do not affect the transition.

## Output
A provisional nine-bit post-click board in `ABCDEFGHI` order, or an undetermined result for a `g2` click starting at `1`.
