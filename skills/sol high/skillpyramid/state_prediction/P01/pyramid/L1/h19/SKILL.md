---
name: state-prediction-p01-h19
description: |
  Predict P01 single-click transitions using provisional rules supported by H19, and mark branches H19 does not resolve.
---

# P01 — Provisional Click Rules from H19

## Purpose
Use H19’s before-and-after boards to make provisional predictions without treating untested behavior as confirmed.

## When to Use
Use when predicting the result of one click on a P01 board from H19’s evidence.

## Inputs / Expected Context
- A nine-bit pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button and its glyph: g1 at A, H, I; g2 at E, F, G; g3 at B, C, D.

## Workflow

### g1 — A, H, I
**Evidence:** Step 2, A: `110011010 → 010011010`; step 5, H: `010100010 → 010100000`; step 6, A: `010100000 → 110100000`; step 7, I: `110100000 → 110100001`. Only the clicked cell changed. A changed in both directions, ruling out a fixed assignment to A.

**Working rule:** Flip the clicked bit on either branch and leave neighbors unchanged. The recordings rule out neighbor flips that would have changed those boards, not conditional effects on other boards. For example, clearing the southeast neighbor on a 0-click would have gone unnoticed: A’s southeast neighbor was already 0, and I’s was out of bounds.

### g2 — E, F, G
**Evidence:** Step 3, E on 1: `010011010 → 010000010`; E and its east neighbor F both went from 1 to 0. Step 8, G on 0: `110100001 → 110100101`; only G changed, and its in-bounds east neighbor H stayed 0.

**Working rule:** Flip the clicked bit. On a 1-click, clear the east neighbor; on a 0-click, leave neighbors unchanged. H19 does not distinguish clearing from flipping east on a 1-click when that neighbor starts at 0. Clearing east on both branches also fits because H was already 0. Flipping east on both branches does not fit because it would have changed H.

### g3 — B, C, D
**Evidence:** Step 1, B: `100011010 → 110011010`; step 4, D: `010000010 → 010100010`. Both were 0-clicks, and only the clicked bit changed.

**Working rule:** On a 0-click, set the clicked bit to 1 and leave the rest unchanged. Leave the 1-click branch undetermined: H19 recorded no 1-click, so flipping the clicked bit and always setting it to 1 both fit the evidence. Neighbor changes are ruled out on the two recorded boards, not on every board.

### Apply the Working Rule
[reuse skill: apply-single-click-rule | when: predicting one H19 click from a pre-click board | provides: glyph-and-original-bit branch selection and simultaneous board updates]

## Verification
Check that the working rules reproduce the recorded H19 transitions. H19’s terminal reward of 1 confirms only that the final board matched the goal; the individual before-and-after boards are the evidence for the transitions.

## Constraints / Guardrails
Do not use the goal, remaining click budget, or terminal reward to choose a transition. A targeted bit can look unchanged when a rule writes its existing value. Do not interpret a provisional prediction as confirmation or an undetermined branch as a no-op.

## Output
A provisional nine-bit next board in `ABCDEFGHI` order, or an undetermined result if the working rule does not cover the click.
