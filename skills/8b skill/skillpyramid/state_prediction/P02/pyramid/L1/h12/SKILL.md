---
name: state-prediction-p02-h12
description: |
  Skill for Instance P02 with toggled cell reuse
---

# Skill for Instance P02

## Purpose
Apply glyph-specific rules to toggle cells using the shared toggle-cell operation for state prediction.

## When to Use
When solving the P02 instance, where cell toggling follows glyph-specific patterns with shared atomic operations.

## Inputs / Expected Context
- Board state with 3x3 grid labeled A-I
- Glyph type (g1, g2, g3) for the clicked cell
- Current cell value (0 or 1) for the clicked cell

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell.
2. **Apply Rule**:  
   - **g1**: [reuse toggle-cell | when: clicked cell is g1 | provides: toggle clicked cell]  
     Then flip the cell directly below (if it exists).  
   - **g2/g3**: [reuse toggle-cell | when: clicked cell is g2/g3 | provides: toggle clicked cell]  
3. **Boundary Handling**:  
   - For g1, ignore the "cell below" if at the bottom row (row 3).  
   - For all glyphs, apply changes simultaneously using the original board state.

## Verification
- Confirm the clicked cell's value is toggled (0↔1) via toggle-cell.  
- For g1, verify the cell directly below is flipped (0↔1) if it exists.  
- Ensure no other cells are modified except those explicitly specified.

## Constraints / Guardrails
- No chained clicks or delayed effects.  
- Neighbor interactions are only specified for g1.  
- All operations are applied simultaneously to the original board state.

## Output
The clicked cell's value is inverted (0↔1) with specified neighbor modifications for g1, using the shared toggle-cell operation.
