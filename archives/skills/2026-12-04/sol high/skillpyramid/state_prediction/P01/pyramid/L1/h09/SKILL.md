---
name: state-prediction-p01-h09
description: |
  Predict a single P01 click using the provisional rules supported by trajectory H09.
---

# P01 — H09 Provisional Click Rules

## Purpose
Use H09’s recorded transitions to predict a post-click board while keeping unobserved branches and competing explanations explicit.

## When to Use
Use for a single click on a P01 board when H09 is the evidence for the prediction.

## Inputs / Expected Context
- The pre-click board as nine bits in `ABCDEFGHI` order (`ABC / DEF / GHI`) and the clicked button.
- P01 glyphs: g1 = A, H, I; g2 = E, F, G; g3 = B, C, D.

## Workflow
Supply the following H09 branches to the executor. An unknown branch does not imply a no-op.

[reuse skill: apply-single-click-rule | when: predicting one P01 click from H09 | provides: glyph and original-bit branch selection, simultaneous board updates, and the resulting board or an undetermined result]

### g1 — A, H, I
- **Clicked 0:** Provisionally set the clicked bit to 1 and leave the rest unchanged. Clicking `I=0` (`010110000 → 010110001`) and `H=0` (`011110001 → 011110011`) changed only the clicked bit. Neither click toggled its in-bounds left neighbor, but both left neighbors were already 0, so clearing the left neighbor would also fit.
- **Clicked 1:** Unknown; H09 recorded no such click.

### g2 — E, F, G
- **Either input bit:** Unknown, including whether the clicked bit changes. H09 recorded no g2 click. A g2 cell staying unchanged during another glyph’s click provides no evidence about what happens when g2 itself is clicked. Use a directly observed g2 transition before inferring a branch.

### g3 — B, C, D
- **Clicked 0:** Provisionally set the clicked bit to 1 with no other change. Clicking `C=0` (`010110001 → 011110001`) left B at 1, ruling out a left toggle for that example. Setting B to 1 would have been invisible.
- **Clicked 1:** Provisionally set the clicked bit to 0 and set its immediate left neighbor to 1 if present. Clicking `D=1` (`011110011 → 011010011`) changed only D, which has no left neighbor. Clicking `B=1` (`011010011 → 101010011`) and `C=1` (`101010011 → 110010011`) changed the clicked bit to 0 and the left neighbor from 0 to 1. Both setting and toggling the left neighbor fit these observations; no recorded click in this branch had a left neighbor already at 1.

## Verification
Check that the proposed branches reproduce the recorded transitions above. Replay confirms consistency with H09, not which competing rule holds on untested boards.

## Constraints / Guardrails
H09 earned terminal reward 0 because its final board `110010011` differed from the goal `010000100`. This does not invalidate the recorded transitions. There was no intermediate reward, and neither the goal nor the remaining click budget affects a transition.

## Output
The predicted nine-bit board in `ABCDEFGHI` order, or an undetermined result if H09 supplies no applicable branch.
