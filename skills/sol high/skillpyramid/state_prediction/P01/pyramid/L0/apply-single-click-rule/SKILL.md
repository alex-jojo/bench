---
name: apply-single-click-rule
description: |
  Apply one supplied glyph-and-bit click rule to a 3×3 binary board and return the resulting state in ABCDEFGHI order.
---

# Apply a Single Click Rule

## Purpose
Execute a supplied rule for one click without inferring missing behavior or treating a provisional rule as confirmed.

## When to Use
Use when you have a pre-click board, a clicked button, its glyph, and a rule to apply.

## Inputs / Expected Context
- Nine bits in row-major order: `ABC / DEF / GHI`.
- The clicked button and its glyph.
- The supplied rule, with branches keyed by glyph and the clicked cell’s original bit.

## Workflow
1. Read the clicked cell’s glyph and bit from the pre-click state. Select the matching branch. If the supplied rule does not determine the result, report it as undetermined rather than assuming a no-op or borrowing another branch.
2. Resolve each target relative to the clicked cell’s row and column. Skip targets outside the 3×3 board without wrapping.
3. Evaluate all conditions and compute all writes from the original board. A flip uses the complement of the target’s original bit; a set writes the specified value.
4. Apply the computed writes simultaneously to a copy of the original board. Preserve every untargeted bit and do not trigger further clicks.

## Verification
Check that the result contains nine bits in `ABCDEFGHI` order, that each in-bounds write matches the selected branch evaluated on the original board, and that every untargeted bit is unchanged. A targeted bit need not change if the rule writes its existing value.

## Constraints / Guardrails
The goal, remaining click budget, and terminal reward do not affect the transition. Applying a provisional rule produces a prediction, not evidence that the rule holds on untested boards.

## Output
The resulting nine-bit board in `ABCDEFGHI` order, or an undetermined result if the supplied rule is insufficient.
