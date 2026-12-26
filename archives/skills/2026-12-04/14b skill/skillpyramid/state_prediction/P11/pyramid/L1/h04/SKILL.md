---
name: state-prediction-p11-h04
description: |
  Skill for Instance P11 with cell toggle reuse
---

# Skill for Instance P11

## Purpose
Execute glyph-specific cell operations with neighbor effects, delegating core cell toggling to a reusable atomic skill.

## When to Use
When interacting with the 3×3 grid for Instance P11, following glyph-specific rules for g1, g2, and g3.

## Inputs / Expected Context
- A 3×3 grid with cells containing values 0 or 1
- A click event on a specific cell (identified by its position in the grid)
- Glyph-specific rules for g1, g2, and g3

## Workflow
1. **g1**:
   - When a **g1** cell is clicked **and its value is 0**:
     - [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell value]
     - Toggle the adjacent cell to the right (if within bounds)
2. **g2**:
   - When a **g2** cell is clicked **and its value is 1**:
     - [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell value]
3. **g3**:
   - When a **g3** cell is clicked:
     - [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell value]

## Verification
- Confirm the clicked cell's value was toggled via the reused `cell-toggle` skill
- For **g1**, verify the right neighbor cell was toggled (if within bounds)
- Ensure no unintended changes to other cells

## Constraints / Guardrails
- Apply changes simultaneously using the original board state
- Only modify cells within the 3×3 grid boundaries
- Do not trigger chained clicks or additional operations

## Output
- **g1**: Clicked cell and right neighbor toggled (if applicable)
- **g2**: Clicked cell toggled
- **g3**: Clicked cell toggled
