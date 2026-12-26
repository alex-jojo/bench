---
name: state-prediction-p01-h04
description: |
  Predict one click on the P01 board using provisional rules supported by trajectory H04.
---

# Predict P01 Clicks from H04

## Purpose
Use H04’s recorded transitions to predict the next board while keeping untested branches and alternative explanations explicit.

## When to Use
Use when predicting a single P01 click from the H04 evidence or replaying a recorded H04 transition.

## Inputs / Expected Context
- A nine-bit pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button. In P01, `g1` is on A, H, and I; `g2` is on E, F, and G; `g3` is on B, C, and D.

## Workflow
Use the provisional rules below as input to the single-click executor.

[reuse skill: apply-single-click-rule | when: predicting one click with the H04 rules | provides: the next board or an undetermined result if the matching branch is unresolved]

### g1 — A, H, I
- **Provisional rule:** For either clicked bit, flip only the clicked cell.
- **Evidence:** Step 2, `I=0`: `000001010 → 000001011`. Step 3, `H=1`: `000001011 → 000001001`.
- **Limits:** Both branches were observed only on the bottom row. A mandatory left-neighbor flip is ruled out in both cases, but setting H to `1` on the I click or clearing G on the H click would have left the recorded results unchanged. Effects below the clicked cell were clipped and remain untested.

### g2 — E, F, G
- **Provisional rule:** On `1`, clear the clicked cell and set its immediate right neighbor to `1` if present. The `0` branch is unresolved.
- **Evidence:** Step 1, `G=1`: `000001100 → 000001010`. G turned off, H turned on, and nothing else changed.
- **Limits:** Toggling the right neighbor also fits because H started at `0`; the rules differ when that neighbor starts at `1`. G was on the bottom-left corner, so effects to its left or below were not tested.

### g3 — B, C, D
- **Provisional rule:** On `0`, set only the clicked cell to `1`. The `1` branch is unresolved.
- **Evidence:** Step 4, `D=0`: `000001001 → 000101001`. Step 5, `C=0`: `000101001 → 001101001`.
- **Limits:** The cell directly below stayed at `0` under D and at `1` under C, ruling out a mandatory flip or fixed-value write below for this branch. Other effects could be conditional or hidden by clipping or an already-matching value. For example, clearing the left neighbor still fits: D has none, and B was already `0` when C was clicked.

## Verification
Replay all five recorded clicks and compare each full predicted board with its recorded successor. Agreement confirms that the provisional rules fit H04, not that they generalize to untested boards.

## Constraints / Guardrails
Do not treat an unobserved branch as a no-op. The goal, remaining click budget, and reward do not affect the transition. H04 earned terminal reward `0` because its final board `001101001` did not match the goal `110000110` when the budget ran out; that outcome does not invalidate the recorded transitions.

## Output
A provisional nine-bit successor in `ABCDEFGHI` order, or an undetermined result if the matching branch is unresolved.
