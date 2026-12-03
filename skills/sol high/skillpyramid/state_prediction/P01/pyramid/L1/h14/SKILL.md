---
name: state-prediction-p01-h14
description: |
  Predict a single P01 click using provisional rules from trajectory H14, and report untested branches as undetermined.
---

# P01 — H14 Provisional Click Prediction

## Purpose
Use the transitions recorded in H14 to predict a click while distinguishing observed changes from behavior that remains untested.

## When to Use
Use for a single click on the P01 board when H14 is the basis for the prediction.

## Inputs / Expected Context
- The pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button. In P01, `g1` is A, H, I; `g2` is E, F, G; and `g3` is B, C, D.
- The H14 evidence below. Step numbers refer to H14, and changed-cell lists come from comparing all nine bits before and after each click.

## Workflow

### g1 — A, H, I
- **Evidence:** Step 1 (`I=0`) changed only `I: 0→1`. Steps 2 and 8 (`H=1`) changed only `H: 1→0`; step 7 (`I=1`) changed only `I: 1→0`. Every in-bounds immediate neighbor of H was `1` in step 2 and `0` in step 8, yet none changed.
- **Provisional rule:** For either original bit, flip only the clicked cell. The paired H clicks rule out unconditional flips and fixed-value writes at the tested neighbor offsets for the `1` branch, but do not test southward effects. For the `0` branch, I’s in-bounds neighbors were already `1`, so writing `1` would have been invisible, but flipping them would not. A was never clicked.

### g2 — E, F, G
- **Evidence:** Step 3 (`G=1`) changed `G: 1→0` and its east neighbor `H: 0→1`. Step 4 (`E=1`) changed `E: 1→0` and its east neighbor `F: 1→0`. No other bits changed. Both original east-neighbor values were tested, ruling out a fixed-value write there.
- **Provisional rule:** On `1`, flip the clicked cell and its immediate east neighbor, if present. This predicts flipping only F when F is clicked from `1`. Silent writes elsewhere are not excluded: writing `0` northwest would fit both observations because E’s northwest cell was already `0` and G has no northwest cell. The `0` branch is entirely untested; report it as undetermined.

### g3 — B, C, D
- **Evidence:** Step 5 (`D=1`) changed only `D: 1→0`; step 6 (`C=0`) changed only `C: 0→1`.
- **Provisional rule:** For either original bit, flip only the clicked cell. Each branch has just one boundary example. These clicks rule out unconditional flips of the neighbors present in those cases, but not writes that preserve the observed bits, such as writing `0` east of D or west of C. B and offsets clipped in the recorded clicks remain untested.

Pass the pre-click board, clicked button, glyph, and provisional rule to the executor without filling in any missing branch.

[reuse skill: apply-single-click-rule | when: evaluating one click under the H14 provisional rules | provides: glyph-and-original-bit branch selection, simultaneous updates with boundary clipping, and the resulting board or an undetermined result]

## Verification
When checking the provisional rules against H14, compare all nine output bits with each recorded post-click board. Agreement shows that the rules fit those observations; it does not confirm behavior on untested boards.

## Constraints / Guardrails
H14’s terminal reward of `0` means its final board `001000000` missed the goal `010000101`. It does not invalidate the recorded transitions. Neither the goal nor the remaining click budget selects the transition rule.

## Output
Return the predicted nine-bit board in `ABCDEFGHI` order, or report the result as undetermined if H14 supplies no applicable branch.
