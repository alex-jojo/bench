---
name: state-prediction-p10-h04
description: |
  Skill for Glyph Transition Rules with Cell Toggle Reuse
---

# Skill for Glyph Transition Rules with Cell Toggle Reuse

## Purpose
Apply glyph-specific transition rules based on cell state, using a reusable cell toggle operation.

## When to Use
- When handling cell clicks with state-dependent glyph rules
- As a specialized skill for grid-based state transitions

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)
- The glyph type (g1, g2, g3) of the clicked cell

## Workflow
1. Identify the glyph of the clicked cell (g1, g2, or g3)
2. Check its original state (0 or 1) before the click
3. Apply the following rules:
   - **g1**: [reuse skill: toggle-cell-value | when: cell is 0 | provides: cell toggle]  
     Toggle the cell if it was 0 before the click
   - **g2**: [reuse skill: toggle-cell-value | when: cell is 0 | provides: cell toggle]  
     Toggle the cell and its adjacent cells if it was 0 before the click
   - **g3**: [reuse skill: toggle-cell-value | when: cell is 1 | provides: cell toggle]  
     Toggle the cell if it was 1 before the click
4. Simultaneously apply changes using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1) as per glyph rules
- Ensure neighboring cells are toggled for g2 when applicable
- Validate no unintended state changes occur

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors for g2
- Respects board boundaries (no wrap-around)
- Must be applied simultaneously with other cell changes
- No action taken for unobserved state transitions

## Output
The clicked cell's value is flipped (0 ↔ 1) according to glyph-specific rules, with adjacent cells toggled for g2 when conditions are met.
