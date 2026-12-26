---
name: state-prediction-p01-h16
description: |
  Predict one P01 click using the provisional branches supported by the H16 trajectory.
---

# P01 — H16 Provisional Click Rules

## Purpose
Use the H16 observations to predict a single click while keeping untested behavior distinct from observed transitions.

## When to Use
Use when predicting the result of one P01 click under the H16 hypotheses.

## Inputs / Expected Context
The pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`) and the clicked button. In P01, A, H, and I are g1; E, F, and G are g2; B, C, and D are g3.

## Workflow

### g1 — A, H, I
- **Evidence:** H16 step 4, `110100001 → 010100001`, changed only A from 1 to 0. Step 6, `011100001 → 111100001`, changed only A from 0 to 1.
- **Provisional branch:** For either original bit, flip only the clicked cell. Both values were tested only at corner A, with B and D at 1 and E at 0. Unconditional flips of in-bounds neighbors are ruled out there, but setting B or D to 1 would have been invisible. Other positions and neighbor patterns remain untested.

### g2 — E, F, G
- **Evidence:** H16 step 2, `110110001 → 110101001`, cleared E and changed its east neighbor F from 0 to 1. Step 3, `110101001 → 110100001`, cleared only F, whose east neighbor is off-board.
- **Provisional branch:** For an original 1, clear the clicked cell and set its immediate east neighbor to 1 if in bounds. Step 2 rules out a self-only rule. Setting and flipping east both fit the evidence because the only observed in-bounds east target started at 0. Behavior when east starts at 1 remains unverified. The branch for an original 0 is undetermined.

### g3 — B, C, D
- **Evidence:** H16 step 1, `110010001 → 110110001`, changed only D from 0 to 1. Step 5, `010100001 → 011100001`, changed only C from 0 to 1.
- **Provisional branch:** For an original 0, set only the clicked cell to 1. The observations rule out required extra in-bounds flips in those two cases, but not clearing the cell below, which was already 0 both times. No click on a g3 cell starting at 1 was recorded; that branch is undetermined.

Pass the pre-click board, clicked button, glyph, and H16 branch definitions to the executor. Leave unresolved branches unspecified.

[reuse skill: apply-single-click-rule | when: predicting one click from the H16 branch definitions | provides: simultaneous rule application on the original board or an undetermined result]

## Verification
Check that the provisional branches reproduce the recorded H16 transitions above. Agreement verifies consistency with those observations, not correctness on untested boards.

## Constraints / Guardrails
H16 earned terminal reward 0 because `111100001` did not match the goal `001110010`. That does not invalidate the recorded transitions. Neither the goal nor the remaining click count is an input to the click rule.

## Output
A provisional nine-bit post-click board in `ABCDEFGHI` order, or an undetermined result if H16 supplies no branch for the click.
