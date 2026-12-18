---
name: state-prediction-p11-h04
description: |
  Applies glyph-specific transition rules using the core toggle operation for 3x3 board
---

# Skill for Glyph-Specific Transition Rules

## Purpose
Applies glyph-specific neighbor interactions on top of the core toggle operation for glyphs g1, g2, g3.

## When to Use
- When handling transition rules for glyphs g1, g2, g3 in the 3x3 board
- After initializing the board state and identifying the clicked cell's glyph

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes

## Workflow
1. [reuse skill: toggle-clicked-cell | when: cell clicked | provides: cell toggle]  
   - Flip the clicked cell's value (0↔1) using the core operation  
2. Determine the glyph of the clicked cell (g1, g2, or g3)  
3. Apply neighbor interactions:  
   - If glyph is g1: flip the cell below (row+1, same column)  
   - If glyph is g2: flip the cell to the right (same row, column+1)  
   - If glyph is g3: flip the cell to the right (same row, column+1)  

## Verification
- Confirm the clicked cell's value has flipped  
- Validate that specified neighbors (below/right) have been flipped according to glyph rules  
- Ensure no unintended neighbor interactions occur  

## Constraints / Guardrails
- Must use the original board state for all updates  
- Neighbor interactions are limited to explicitly defined patterns  
- Applies only to glyphs g1, g2, g3 as specified  

## Output
- The clicked cell's value is flipped (0↔1)  
- Specified neighbors (below/right) are flipped according to glyph rules  
- All other cells remain unchanged
