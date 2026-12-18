---
name: toggle-clicked-cell
description: |
  Toggles the value of a clicked cell (0 ↔ 1) using the original board state
---

# Toggle Clicked Cell

## Purpose
Flips the value of a clicked cell between 0 and 1. This is the fundamental operation shared across all glyph-specific rules.

## When to Use
- When any cell (g1, g2, or g3) is clicked
- As the base operation for all glyph transition rules

## Inputs / Expected Context
- The clicked cell's identifier (e.g., A, B, C)
- The cell's original value (0 or 1) before the click
- The board state prior to the click

## Workflow
1. **Identify the clicked cell** (e.g., A, B, C)
2. **Check the original value** of the cell (0 or 1)
3. **Flip the value**:
   - 0 becomes 1
   - 1 becomes 0
4. **Apply the change** using the original board state (no chaining)
5. **Ignore boundary effects** (no additional neighbor changes)

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure no other cells have been modified

## Constraints / Guardrails
- **No neighbor interactions**: Only the clicked cell is affected
- **Boundary handling**: Cells at edges have no additional constraints
- **No chaining**: Changes are applied simultaneously using the original state

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- All other cells remain unchanged
