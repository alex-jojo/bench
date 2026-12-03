---
name: state-prediction-p01-h08
description: |
  Predict one P01 click using provisional glyph-and-bit rules supported by the H08 trajectory.
---

# P01 — H08 Provisional Click Rules

## Purpose
Use the H08 observations to predict a single click while keeping untested branches and alternative explanations explicit.

## When to Use
Use for a P01 click when H08 is the evidence for the prediction.

## Inputs / Expected Context
- The pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button and its P01 glyph: `g1` for A, H, I; `g2` for E, F, G; `g3` for B, C, D.

## Workflow
Supply the H08 branches below to the executor. An unobserved branch is unknown, not a no-op.

[reuse skill: apply-single-click-rule | when: predicting one click from the H08 branches | provides: branch selection and simultaneous board updates]

### g1 — A, H, I
- **Clicked `1`:** Provisionally clear the clicked cell only.
- **Clicked `0`:** Unknown; H08 recorded no such click.
- **Evidence:** Step 3, `I`: `000100001 → 000100000`. Only I changed. This rules out a flip of any other in-board cell on that click, but not a write that left a bit unchanged. The bottom-right position cannot reveal effects aimed off-board.

### g2 — E, F, G
- **Clicked `0`:** Provisionally set the clicked cell to `1` only.
- **Clicked `1`:** Provisionally clear the clicked cell and its immediate right neighbor, if present.
- **Evidence:** Steps 1–2, `E` twice: `000101001 → 000111001 → 000100001`. F started at `1` on both clicks. It stayed at `1` on the first click, ruling out a right-neighbor flip there, and cleared on the second, ruling out a self-only rule for that condition. Neither branch was tested with F initially `0`; on the `1` branch, clearing and toggling would differ in that case.

### g3 — B, C, D
- **Clicked `0`:** Provisionally set the clicked cell to `1` only.
- **Clicked `1`:** Provisionally clear the clicked cell and set its immediate left neighbor to `1`, if present.
- **Evidence:** Step 4, `D`: `000100000 → 000000000`. D had no left neighbor, consistent with clipping. Steps 5–6, `C` twice: `000000000 → 001000000 → 010000000`. The first C click was observed only on an all-zero board. The second rules out a self-only rule for that condition. Setting and toggling B both fit the observed `0 → 1`; a left neighbor already at `1` was not tested.

## Verification
Check that the provisional branches reproduce all six recorded H08 transitions. Matching the observations does not distinguish rules that produce the same writes on those inputs.

## Constraints / Guardrails
These branches are working predictions, not guarantees for untested boards. H08’s terminal reward of `1` confirms only that the final board matched the recorded goal. Neither the goal nor the remaining clicks affect the transition.

## Output
A provisional nine-bit board in `ABCDEFGHI` order, or an undetermined result if H08 supplies no applicable branch.
