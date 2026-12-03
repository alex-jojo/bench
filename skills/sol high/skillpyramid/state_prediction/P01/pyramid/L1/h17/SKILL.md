---
name: state-prediction-p01-h17
description: |
  Predict one P01 click using H17’s provisional glyph-and-bit rules, with the evidence and limits for each prediction.
---

# P01 H17 Provisional State Prediction

## Purpose
Predict the next board using H17’s transition hypotheses without treating them as confirmed on untested boards.

## When to Use
Use when predicting a single click on P01 under the H17 hypotheses.

## Inputs / Expected Context
- The pre-click board as nine bits in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button. P01 assigns g1 to A, H, I; g2 to E, F, G; and g3 to B, C, D.

## Workflow
Supply the provisional rules below to the single-click executor with the pre-click board and clicked button.

[reuse skill: apply-single-click-rule | when: predicting one P01 click under H17 | provides: single-click execution of the supplied H17 rules]

### g1 — A, H, I
**Provisional rule:** Flip only the clicked bit, whether it starts at `0` or `1`.

**Evidence and limits:** H17 steps 2, 4, and 7 changed only `A: 0→1`, `A: 1→0`, and `I: 1→0`, respectively. These clicks rule out a mandatory flip of any neighbor in bounds for the recorded click, but not clipped effects or effects conditional on untested board states. H was not clicked, and A was the only g1 button clicked at `0`.

### g2 — E, F, G
**Provisional rule:** Flip the clicked bit and, for either starting bit, set the immediate right neighbor to `1` if it exists. This predicts no neighbor update at F.

**Evidence and limits:** H17 step 5 changed `G: 0→1` and `H: 0→1`; step 8 changed `E: 1→0` and `F: 0→1`. A self-only rule fails on both clicks. The right neighbor started at `0` both times, so setting and flipping it both fit the evidence and may differ when it starts at `1`. F itself was not clicked.

### g3 — B, C, D
**Provisional rule:** Flip the clicked bit. If it started at `1`, also set the immediate left neighbor to `1` if it exists. If it started at `0`, make no neighbor update.

**Evidence and limits:** H17 steps 1 and 3 changed only `C: 0→1` and `B: 0→1`, respectively. Their left neighbors stayed at `0` and `1`, respectively, ruling out an unconditional left flip or a constant left write for the recorded `0` clicks. Step 6 changed `B: 1→0` and `A: 0→1`, ruling out a self-only rule for that click. Setting and flipping the left neighbor both fit this one `1` click because A started at `0`. D and effects above the clicked cell were not tested.

## Verification
When checking a prediction against an H17 step, compare the full resulting board. Each step description above lists every changed cell; all other cells stayed unchanged. Agreement with a recorded step does not distinguish rules that produce the same result on that board.

## Constraints / Guardrails
The goal and remaining click budget do not affect the transition. H17 earned terminal reward `1` because its final board matched the goal; individual clicks earned no reward. Keep distinctions that the recorded clicks could not resolve provisional.

## Output
The predicted nine-bit board in `ABCDEFGHI` order.
