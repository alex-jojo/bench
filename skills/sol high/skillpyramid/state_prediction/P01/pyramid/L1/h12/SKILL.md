---
name: state-prediction-p01-h12
description: |
  Predict one P01 click using the provisional glyph rules supported by the H12 trajectory.
---

# Predict a P01 Click from H12 Evidence

## Purpose
Use H12’s recorded transitions to predict one click while distinguishing observed effects from provisional rules.

## When to Use
Use when predicting a single P01 click from H12 evidence. A branch with no recorded clicks remains undetermined.

## Inputs / Expected Context
- The nine-bit pre-click board in `ABC / DEF / GHI` order and the clicked button.
- P01 glyphs: g1 at A, H, I; g2 at E, F, G; g3 at B, C, D.

## Workflow
Use the provisional rules below as the supplied rule. Leave unobserved branches unspecified.

[reuse skill: apply-single-click-rule | when: predicting one click from the H12 rules | provides: glyph-and-original-bit branch selection and simultaneous board updates]

### g1 — A, H, I
- **Provisional rule:** For a `0` click, set only the clicked cell to `1`. No `1` click was recorded.
- **Evidence:** Step 5, `I=0`: `000010000 → 000010001`. Only I changed; F and H stayed `0`, and diagonal E stayed `1`. This rules out unconditional flips of I’s in-bounds neighbors in that case, but cannot detect writes that preserve existing bits or effects in clipped directions.

### g2 — E, F, G
- **Provisional rule:** For a `0` click, set only the clicked cell to `1`. No `1` click was recorded.
- **Evidence:** Step 1, `E=0`: `010100000 → 010110000`. Only E changed. All eight neighbors were in bounds: B and D stayed `1`, and the other six stayed `0`. This rules out a fixed neighbor flip for this branch, but not conditional effects on other boards or writes that preserve existing bits.

### g3 — B, C, D
- **Provisional rule:** Flip the clicked bit. For a `0` click, leave neighbors unchanged. For a `1` click, clear the immediate west neighbor if it is in bounds.
- **Evidence:** Step 2, `D=1`: `010110000 → 010010000`. Only D cleared; its west target was out of bounds. Step 3, `C=0`: `010010000 → 011010000`. Only C changed, leaving west neighbor B at `1`; clearing or flipping B does not fit this observation. Step 4, `C=1`: `011010000 → 000010000`. Both C and B cleared.
- **Unresolved:** For a `1` click, both clearing and flipping the west neighbor fit the observed `1 → 0`. No `1` click had an in-bounds west neighbor already at `0`, and D’s clipped west target does not resolve the difference. Other neighbor effects on untested boards remain possible.

## Verification
Check the provisional rules against the recorded before-and-after boards above. H12’s terminal reward of `1` confirms only that the final board matched the goal; the individual transitions support the rule hypotheses.

## Constraints / Guardrails
Do not treat an unobserved branch as a no-op or a provisional rule as confirmed. Do not use the goal, remaining click budget, or terminal reward to choose a rule.

## Output
A predicted nine-bit board in `ABCDEFGHI` order, or an undetermined result if the H12 rules do not specify the clicked branch.
