---
name: state-prediction-p01-h18
description: |
  Skill for Transition Rules in Instance P01 with reused toggle operation
---

# Skill for Transition Rules in Instance P01

## Purpose
Applies glyph-specific transition rules using a shared toggle operation for cell value flipping.

## When to Use
- When applying transition rules for instance P01
- After delegating base toggle operation to `toggle-clicked-cell`

## Inputs / Expected Context
- The clicked cell's identifier (e.g., A, B, C)
- The cell's original value (0 or 1) before the click
- The board state prior to the click
- Glyph type (g1, g2, or g3) of the clicked button

## Workflow
1. **Identify Glyph:** Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Base Toggle Operation:**  
   - [reuse skill: toggle-clicked-cell | when: any cell click | provides: cell value flip]  
3. **Check Clicked Cell State:**  
   - For g2: If the original clicked value was 1, flip its right neighbor (if within bounds).  
4. **Boundary Conditions:**  
   - Neighbors outside the board (e.g., right neighbor of column 3) are ignored.  
   - Ensure all updates are applied simultaneously using the original board state.  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1) via `toggle-clicked-cell`
- Validate glyph-specific neighbor rules (e.g., g2's right neighbor flip)
- Ensure no other cells have been modified unintentionally

## Constraints / Guardrails
- **No neighbor interactions**: Only the clicked cell is affected by base toggle
- **Boundary handling**: Cells at edges have no additional constraints
- **No chaining**: Changes are applied simultaneously using the original state
- **Glyph specificity**: Rules for g1, g2, and g3 remain distinct and unmerged

## Output
- The clicked cell's value is flipped (0 ↔ 1) via `toggle-clicked-cell`
- Glyph-specific neighbor updates (e.g., g2's right neighbor flip) are applied
- All other cells remain unchanged
