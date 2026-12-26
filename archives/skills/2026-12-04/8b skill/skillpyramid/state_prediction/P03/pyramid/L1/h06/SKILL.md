---
name: state-prediction-p03-h06
description: |
  Applies glyph-specific toggle rules using the shared toggle-cell-value operation
---

# Skill for Glyph-Specific Toggle Rules

## Purpose
Applies glyph-specific toggle rules to cells by reusing the shared toggle-cell-value operation for consistent value flipping.

## When to Use
- When handling transitions for glyphs g1, g2, or g3
- When the task requires glyph-specific toggle behavior based on cell value

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before clicking.  
3. **Apply glyph-specific rules**:  
   - **g1**: [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell value] if it was 0. If it was 1, [reuse skill: toggle-cell-value | ...] and adjacent cells.  
   - **g2**: [reuse skill: toggle-cell-value | ...] if it was 1. If it was 0, [reuse skill: toggle-cell-value | ...].  
   - **g3**: [reuse skill: toggle-cell-value | ...] if it was 1. If it was 0, [reuse skill: toggle-cell-value | ...] and adjacent cells.  
4. **Simultaneously update** all affected cells using the original board state.

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighbor toggles are applied per glyph rules
- Validate no unintended side effects

## Constraints / Guardrails
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered
- **State preservation**: All changes are applied based on the board state before the click
- **No neighbor effects**: The shared toggle operation does not modify adjacent cells; neighbor toggles are handled explicitly per glyph rules

## Output
- The clicked cell's value is toggled (0 ↔ 1)
- Glyph-specific neighbor toggles are applied as defined
- All other cells remain unchanged
