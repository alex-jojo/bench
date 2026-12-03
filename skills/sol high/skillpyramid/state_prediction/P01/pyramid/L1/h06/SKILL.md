---
name: state-prediction-p01-h06
description: |
  Predict one P01 click using provisional rules supported by the H06 trajectory, or report the result as undetermined.
---

# Predict One P01 Click from H06

## Purpose
Use H06 observations to predict a single click without treating the working rules as uniquely identified.

## When to Use
Use for a single-click prediction on the P01 board when H06 is the evidence base.

## Inputs / Expected Context
A pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`) and the clicked button. In P01, A, H, and I are `g1`; E, F, and G are `g2`; and B, C, and D are `g3`.

## Workflow
Supply the provisional branches below as the click rule.

[reuse skill: apply-single-click-rule | when: applying an H06 click prediction | provides: branch selection and simultaneous board update, or an undetermined result]

### g1 — A, H, I
**Working rule:** Flip only the clicked bit for either starting value.

**Evidence and limits:** H started at `0` and changed alone in steps 2 (`101010100 → 101010110`) and 6 (`011010000 → 011010010`). Its west neighbor G started at `1` in step 2 and `0` in step 6, ruling out an unconditional west-neighbor flip on the `0` branch. I started at `0` and changed alone in step 7 (`011010010 → 011010011`). All three `0` clicks were on the bottom row, so effects below the clicked cell are untested. A started at `1` and changed alone in step 4 (`101010000 → 001010000`); it was the only `1` click for `g1`, with north and west clipped.

### g2 — E, F, G
**Working rule:** On `1`, clear the clicked cell and its immediate east neighbor if present. The `0` branch is unresolved.

**Evidence and limits:** In step 3, clicking G at `1` changed `101010110 → 101010000`: G and H immediately to its east both went `1→0`, with no other changes. This rules out a self-only rule for that click. Flipping east instead of clearing it fits equally well because H started at `1`. Other placements and an east neighbor starting at `0` are untested.

### g3 — B, C, D
**Working rule:** Flip only the clicked bit for either starting value.

**Evidence and limits:** D started at `1` and changed alone in step 1 (`101110100 → 101010100`). B started at `0` and changed alone in step 5 (`001010000 → 011010000`). Both had an in-bounds east neighbor that stayed at `1`, ruling out an unconditional east flip under those conditions. Setting east to `1` also fits; an east neighbor starting at `0` is untested. North of B was clipped on the `0` branch, and west of D was clipped on the `1` branch.

## Verification
Replay the recorded clicks against the supplied branches and compare the full resulting boards with the observed transitions. A match establishes consistency with H06, not correctness on untested boards.

## Constraints / Guardrails
Do not substitute a branch from another trajectory for the unresolved `g2` click at `0`. H06 earned terminal reward `0` because its final state `011010011` did not match the goal `101000011`. That outcome does not invalidate the recorded transitions. Neither the goal nor the remaining click budget enters the prediction.

## Output
A provisional nine-bit prediction in `ABCDEFGHI` order, or an undetermined result when the supplied branch is insufficient.
