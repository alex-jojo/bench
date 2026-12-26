---
name: state-prediction-p12-h20
description: |
  Skill for Instance P12 with reused cell-value-flip operation
---

# Glyph-Specific Neighbor Rules for Instance P12

## Purpose
Apply glyph-specific neighbor-flipping rules after reusing the universal cell-value-flip operation for the clicked cell.

## When to Use
When executing a click action on any glyph (g1/g2/g3) in Instance P12, after the cell's value has been toggled.

## Inputs / Expected Context
- The current value of the clicked cell (0 or 1)
- The original board state before any clicks
- Glyph type of the clicked cell (g1/g2/g3)

## Workflow
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell’s original value** (0 or 1).
3. **Apply the rule**:
   - For **g1** on 0: 
     - [reuse skill: cell-value-flip | when: cell value is 0 | provides: toggled cell value]
     - Flip the clicked cell's down neighbor (if within bounds).
   - For **g2** on 0: 
     - [reuse skill: cell-value-flip | when: cell value is 0 | provides: toggled cell value]
     - Flip the clicked cell's up neighbor (if within bounds).
   - For **g3** on 0: 
     - [reuse skill: cell-value-flip | when: cell value is 0 | provides: toggled cell value]
     - No neighbor flips required.
4. **Clip changes at board boundaries** (e.g., no flip for out-of-bounds neighbors).
5. **Do not trigger chained clicks**; apply all changes simultaneously using the original board state.

## Verification
Confirm that:
- The clicked cell's value was toggled using the cell-value-flip operation.
- Neighbor flips (if any) were applied based on the original board state.
- No unintended changes occurred outside the specified rules.

## Constraints / Guardrails
- Only affects the clicked cell and its specified neighbor(s) based on glyph.
- Neighbor flips are applied using the original board state (pre-click).
- Does not trigger chained reactions or additional clicks.
- Rules for g1/g2/g3 on 1 remain unobserved and unimplemented.

## Output
The updated board state reflecting toggled cell value and any specified neighbor flips.
