---
name: glyph-state-conditional-toggle
description: |
  Apply glyph-specific neighbor toggles based on pre-click cell value (0/1)
---

# Glyph State Conditional Toggle

## Purpose
Handle conditional neighbor effects for glyph transitions based on the clicked cell's pre-click value (0 or 1). This capability is reused by all glyph-specific state transition skills.

## When to Use
When implementing glyph-specific rules that require toggling the clicked cell and potentially affecting neighbors, with behavior dependent on the cell's original value.

## Inputs / Expected Context
- Current board state (array of 0/1 values)
- Clicked cell's position (row, column)
- Glyph type of the clicked cell
- Original value of the clicked cell (0 or 1)

## Workflow
[reuse skill: glyph-state-conditional-toggle | when: cell toggle with glyph-specific neighbor rules | provides: board state modification with conditional toggles]
1. Check the clicked cell's original value (0 or 1)
2. Toggle the clicked cell's value (0→1 or 1→0)
3. Apply glyph-specific neighbor effects based on original value:
   - For g1: If original value was 1, toggle cell below (if in bounds)
   - For g3: If original value was 1, toggle cell to the right (if in bounds)
   - For g2: No neighbor effects regardless of value
4. Clip changes at board boundaries (no out-of-bounds toggles)
5. Apply all changes simultaneously using the original board state

## Verification
- Confirm all changes are based on original board state
- Ensure boundary clipping prevents out-of-bounds operations
- Verify no chained clicks are triggered by this operation

## Constraints / Guardrails
- Only applies to single-click operations
- Does not handle multi-step interactions or chained effects
- Requires explicit glyph-specific rules for neighbor effects

## Output
Modified board state with:
- Clicked cell toggled
- Potential neighbor toggles based on original value and glyph rules
- All changes applied simultaneously using original state
