---
name: state-prediction-p01-h15
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, and g3 with base toggle operation reused
---

# Skill: Board Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules to a board state using a reusable base toggle operation for g1/g2 cells and conditional neighbor logic for g3.

## When to Use
- When applying transition rules to a board with glyphs g1, g2, or g3
- After initializing the board state and capturing cell values

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state for simultaneous updates

## Workflow
1. **For g1 or g2**:  
   [reuse skill: toggle-clicked-cell | when: clicked cell is g1 or g2 | provides: toggle clicked cell]  
2. **For g3**:  
   a. Check if the clicked cell is **1** (original value)  
   b. [reuse skill: toggle-clicked-cell | when: clicked cell is g3 | provides: toggle clicked cell]  
   c. If the original value was **1**, toggle the left neighbor (using glyph-specific neighbor rules)  
3. Ensure all changes are applied simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped for g1/g2  
- Verify g3 cells toggle their left neighbor when original value was 1  
- Ensure no other cells have changed unless specified by glyph rules

## Constraints / Guardrails
- **No neighbor effects**: Base toggle only affects the clicked cell  
- **Boundary handling**: Cells at edges have no additional constraints  
- **Glyph specificity**: g3's neighbor rules are handled in separate logic  
- **Original state requirement**: All updates must use the board state before any changes

## Output
- The clicked cell's value is flipped (0↔1) for g1/g2  
- g3 cells toggle their left neighbor if original value was 1  
- All other cells remain unchanged
