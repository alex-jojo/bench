---
name: state-prediction-p01-h05
description: |
  Predict one P01 click using the provisional rules supported by trajectory H05, and report untested branches as undetermined.
---

# P01 H05 Click Prediction

## Purpose
Use H05’s recorded transitions to predict a single click without treating the provisional rules as confirmed on untested boards.

## When to Use
Use when predicting a P01 click from H05 evidence.

## Inputs / Expected Context
- A pre-click board of nine bits in `ABCDEFGHI` order, laid out `ABC / DEF / GHI`.
- The clicked button. P01 glyphs are `g1` for A, H, I; `g2` for E, F, G; and `g3` for B, C, D.

## Workflow
Supply the H05 branches below to the single-click executor. Leave unsupported branches unspecified.

[reuse skill: apply-single-click-rule | when: predicting one P01 click from the H05 branches | provides: branch selection by glyph and original bit, simultaneous board update, or an undetermined result]

### g1 — A, H, I
**Provisional rule:** On a `0` click, set only the clicked bit to `1`. The `1` branch is undetermined.

**Evidence:** H05 step 2 clicked H at `0`: `010000101` → `010000111`. Step 3 clicked A at `0`: `010000111` → `110000111`. Only the clicked bit changed in each case. The in-bounds east neighbor stayed `1` both times, ruling out an unconditional east-neighbor flip on these `0` clicks. Both a self-toggle and a set-to-`1` rule fit. I was not clicked, and neighbor effects under other board conditions remain untested.

### g2 — E, F, G
**Provisional rule:** On either branch, flip only the clicked bit.

**Evidence:** H05 step 1 clicked F at `1`: `010001101` → `010000101`. Step 4 clicked F at `0`: `110000111` → `110001111`. Only F changed in each case. Its north and west neighbors stayed `0`, and its south neighbor stayed `1`. These observations rule out a fixed assignment to F and an unconditional flip of any of those neighbors in the tested cases. E and G were not clicked. Conditional neighbor effects on other boards, including effects at offsets that fall outside the board at F, remain possible.

### g3 — B, C, D
**Rule:** Both branches are undetermined. H05 contains no g3 click. Changes or non-changes to g3 cells during clicks on other glyphs do not test the g3 rule.

## Verification
Check that the provisional branches reproduce all four recorded transitions above. Report an unsupported branch as undetermined, not as an unchanged board.

## Constraints / Guardrails
Do not borrow a rule from another glyph or use the goal, remaining click budget, or reward to select a branch. H05 earned terminal reward `0` because its final board `110001111` did not match the goal `111001010`; that outcome does not invalidate the recorded transitions.

## Output
The predicted nine-bit board in `ABCDEFGHI` order, or an undetermined result if H05 supplies no rule for the selected branch.
