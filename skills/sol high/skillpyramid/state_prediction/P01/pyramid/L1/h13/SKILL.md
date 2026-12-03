---
name: state-prediction-p01-h13
description: |
  Predict one click on the P01 board using provisional rules supported by trajectory H13.
---

# Predict One P01 Click from H13

## Purpose
Use H13 to predict a single click without treating the simplest model that fits the observations as a confirmed rule.

## When to Use
Use when predicting one click in P01 under the H13 model.

## Inputs / Expected Context
A pre-click binary board in `ABCDEFGHI` order, read left to right and top to bottom, and a clicked button. The P01 glyphs are g1 at A, H, I; g2 at E, F, G; and g3 at B, C, D.

## Workflow
Use the provisional branches below as the supplied rule for the click. Leave the g2 `1` branch unspecified.

[reuse skill: apply-single-click-rule | when: applying the H13 model to one click | provides: the resulting board or an undetermined result if the branch is unspecified]

### g1 — A, H, I
**Predict:** Flip only the clicked bit for either input.

**Evidence and limits:** Clicking `0` flipped only the clicked cell at I (step 4), A (step 5), and H (step 6). Clicking `1` at I flipped only I (step 2). The two I clicks show both directions of the flip. These observations rule out effects that would have changed an in-bounds neighbor on those boards, but not an extra southwest flip on `0` (off-board in all three tests), an extra east flip on `1` (off-board at I), or effects conditional on untested board patterns.

### g2 — E, F, G
**Predict:** On `0`, set only the clicked cell to `1`. On `1`, report the result as undetermined; even a self-only flip is untested.

**Evidence and limits:** Clicking E at `0` changed `000100001` to `000110001` (step 1). All eight immediate neighbors were in bounds, so an unconditional flip of any immediate neighbor on this branch is inconsistent with the observation. A write that leaves a neighbor unchanged could still fit: clearing the north neighbor would have left it at `0`. H13 did not click any g2 cell at `1`.

### g3 — B, C, D
**Predict:** Flip only the clicked bit for either input.

**Evidence and limits:** Clicking B at `0` changed `000110000` to `010110000` (step 3), and clicking D at `1` changed `110110011` to `110010011` (step 7). Each changed only the clicked cell. An extra north flip on `0` or west flip on `1` remains possible because the corresponding target was off-board in each test.

## Verification
When checking the model against H13, compare each predicted board with its recorded post-click board. All seven recorded transitions changed only the clicked bit.

## Constraints / Guardrails
A matching prediction does not rule out clipped effects, writes that leave a bit unchanged, or effects on untested boards. H13 ended at `110010011`, not the goal `001001111`. Terminal reward `0` records that mismatch; it does not invalidate the observed transitions.

## Output
A provisional nine-bit post-click board in `ABCDEFGHI` order, or an undetermined result for a g2 click starting at `1`.
