---
name: state-prediction-p07-h03
description: |
  Skill for P07: Glyph Transition Rules with basic-flip reuse
---

# Glyph Transition Rules with basic-flip reuse

## Purpose
Apply glyph-specific flip rules for g1 and g2 cells using the basic-flip operation, with neighbor interactions based on position.

## When to Use
- Clicking a button with glyph g1 or g2
- Neighbor interaction rules are required for g1/g2 cells
- The clicked cell's value is unknown (0 or 1)

## Inputs / Expected Context
- Button glyph (g1 or g2)
- Current cell value (0 or 1)
- Board state (for neighbor verification)

## Workflow
1. **For g1**:  
   - [reuse skill: state-prediction-p07-basic-flip | when: g1 cell clicked | provides: self-flip]  
   - If the cell is not in the bottom row or rightmost column, flip the cell **one right and one down**.  

2. **For g2**:  
   - [reuse skill: state-prediction-p07-basic-flip | when: g2 cell clicked | provides: self-flip]  
   - If the cell is not in the bottom row or rightmost column, flip the cell **two right and one down**.  

3. **Boundary Handling**:  
   - If the target cell is out of bounds, only the clicked cell is flipped via basic-flip.  

## Verification
- Confirm the clicked cell's value is flipped via basic-flip
- Ensure neighbor cells are modified according to position-specific rules
- Validate the operation was applied using the pre-click board state

## Constraints / Guardrails
- Only applies to g1 and g2 glyphs (not g3)
- Neighbor interactions depend on cell position
- Requires explicit glyph confirmation before application

## Output
- Updated board state with clicked g1/g2 cell flipped
- Neighbor cells modified based on position-specific rules
- All other cells remain unchanged
