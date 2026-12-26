---
name: state-prediction-p01-h18
description: |
  Predict P01 click outcomes using provisional glyph-and-bit rules from trajectory H18.
---

# P01 — H18 Provisional Click Rules

## Purpose
Use H18’s before-and-after boards to make provisional one-click predictions while keeping untested behavior unresolved.

## When to Use
Use when predicting the result of a P01 click under the H18 hypotheses.

## Inputs / Expected Context
- A pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button. In P01, A, H, and I have glyph `g1`; E, F, and G have `g2`; B, C, and D have `g3`.

## Workflow
Supply the provisional rules below to the single-click executor.

[reuse skill: apply-single-click-rule | when: predicting one P01 click under H18 | provides: branch selection and simultaneous board update]

### g1 — A, H, I
**Provisional rule:** Flip only the clicked cell for either original bit.

**Evidence and limits:** In H18 steps 2, 5, and 7, H and I each changed `1→0`, and A changed `0→1`. No other cell changed. Setting the right neighbor to `1` on a `1` click also fits: H’s right neighbor, I, was already `1`, and I had no right neighbor. Toggling H’s right neighbor on that click is ruled out because I stayed `1`.

### g2 — E, F, G
**Provisional rule:** Flip the clicked cell. On an original `1`, also set the right neighbor to `1` if it exists. On an original `0`, do not update neighbors.

**Evidence and limits:** In steps 1 and 3, clicking G or E at `1` changed the clicked cell to `0` and its right neighbor from `0→1`. Clicking E again at `0` in step 4 changed E to `1` while F stayed `1`. All other cells stayed unchanged. The repeat rules out always toggling both cells. The only observed `(clicked, right)` pairs were `(1,0)` and `(0,1)`, so always setting the right neighbor to `1` or toggling it only on `1` clicks also fits. No click on right-edge F was tested; under the proposed rule, its right-neighbor update is clipped.

### g3 — B, C, D
**Provisional rule:** On an original `1`, flip only the clicked cell as the simplest fit. The `0` branch is undetermined; do not assume a self-only flip.

**Evidence and limits:** In step 6, clicking D at `1` changed only D (`1→0`). This rules out flipping any in-bounds neighbor on that board, but D is on the left edge, so the click cannot test a left-neighbor effect. It also cannot rule out a write that leaves the bit unchanged, such as setting E to `1` when E is already `1`. No `g3` click at `0` was recorded.

## Verification
Check the provisional rules against H18’s individual before-and-after boards. H18’s terminal reward of `1` confirms only that the final board matched the goal, not that the proposed rules generalize.

## Constraints / Guardrails
Do not treat unchanged bits as proof that no write occurred. Do not promote a provisional branch to a confirmed rule or fill the missing `g3` branch by analogy. The goal, remaining clicks, and reward do not affect the transition.

## Output
A provisional nine-bit prediction in `ABCDEFGHI` order, or an undetermined result for the missing `g3` branch.
