---
name: state-prediction-p01-h06
description: |
  Skill for P01: Glyph Transition Rules with shared toggle operation
---

# Skill for P01: Glyph Transition Rules

## Purpose
Applies glyph-specific transition rules using a shared toggle operation for cell value flipping.

## When to Use
- When handling glyph transition rules for g1, g2, or g3
- As part of state prediction tasks with cell interaction logic

## Inputs / Expected Context
- The clicked cell's identifier (A-I)
- The cell's original value (0 or 1) before the click
- The board state prior to the click
- Glyph type (g1, g2, or g3) for neighbor interaction rules

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (A-I).
2. **Execute Toggle**: [reuse skill: toggle-clicked-cell | when: cell clicked | provides: value flip]
3. **Apply Neighbor Rules**: 
   - For g1: No neighbor interactions observed
   - For g2: No neighbor interactions observed
   - For g3: Neighbor interactions require separate handling per task variant
4. **Boundary Handling**: Clip at board boundaries; no additional constraints
5. **Simultaneous Updates**: Apply all changes using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Validate neighbor interactions match glyph-specific rules
- Ensure no chaining or boundary violations

## Constraints / Guardrails
- **No Chaining**: Changes apply simultaneously using original state
- **Boundary Effects**: Cells at edges have no additional constraints
- **Glyph Specificity**: Neighbor rules vary by glyph type (g1/g2/g3)

## Output
- Clicked cell value flipped (0 ↔ 1)
- Glyph-specific neighbor interactions applied as defined
- All other cells remain unchanged
