---
name: toggle-clicked-cell
description: |
  Toggles the clicked cell's value (0↔1) without affecting neighbors
---

# Toggle Clicked Cell

## Purpose
Flips the value of the clicked cell between 0 and 1. This is the core atomic operation shared across all glyph-specific rules.

## When to Use
- When a cell is clicked and needs its value toggled
- As the base operation for all glyph-specific transition rules

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes

## Workflow
1. [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: toggle operation]
2. Identify the clicked cell's original value (0 or 1)
3. Flip the value (0→1 or 1→0) for the clicked cell
4. Leave all neighboring cells unchanged
5. Apply the change simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no neighboring cells have been modified

## Constraints / Guardrails
- No neighbor interactions are allowed
- Must use the original board state for all updates
- Applies to all glyphs (g1, g2, g3) as the base operation

## Output
- The clicked cell's value is flipped (0↔1)
- All other cells remain unchanged
