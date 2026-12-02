---
name: state-prediction-p02-h19
description: |
  Skill for P02: Glyph Transition Rules with Toggle Cell Reuse
---

# Skill for P02: Glyph Transition Rules with Toggle Cell Reuse

## Purpose
Apply glyph-specific transition rules after toggling the clicked cell using a shared toggle-cell operation.

## When to Use
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires combining base cell toggling with glyph-specific logic

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. Identify the clicked cell's position (A-I) and current value
2. [reuse skill: toggle-cell | when: any cell click | provides: toggles the cell]
3. Check the glyph and original value:
   - For **g1**:
     - If original value was **1**, toggle the cell directly below (if within bounds)
   - For **g3**:
     - No additional steps needed (toggle-cell already handles the base toggle)
   - For **g2**:
     - Rules remain unresolved (no observed transitions)
4. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighboring cells remain unchanged
- Validate that all updates occur simultaneously
- For g1, verify the cell below was toggled when original value was 1

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell and its specific targets are modified

## Output
- The clicked cell's value is inverted (0 ↔ 1)
- For g1, the cell below is toggled when original value was 1
- All other cells remain in their original state
