---
name: state-prediction-p07-h05
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with basic-flip delegation
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3 using a reusable basic-flip operation for g1/g2 cells.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires neighbor-based flipping logic for g1/g2
- Needs to preserve g3-specific rules

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)
- [reuse skill: state-prediction-p07-basic-flip | when: g1/g2 flip condition met | provides: toggle g1/g2 cell]

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button.  
2. **Count Neighbors**: For the clicked cell, count how many neighbors are 1 (ignoring boundaries).  
3. **Apply Rule**:  
   - For **g1**: If neighbor 1s are even, [reuse skill: state-prediction-p07-basic-flip | when: neighbor count is even | provides: toggle g1 cell].  
   - For **g2**: If neighbor 1s are odd, [reuse skill: state-prediction-p07-basic-flip | when: neighbor count is odd | provides: toggle g2 cell].  
   - For **g3**: Flip if neighbor 1s are even (tentative, based on partial evidence).  
4. **Simultaneous Updates**: Apply changes to all cells based on their original states before the click.  

## Verification
- Confirm g1/g2 cells flip only when neighbor conditions are met  
- Validate g3 rules follow their specific logic  
- Ensure no neighboring cells are modified unless explicitly stated  
- Verify the operation uses the pre-click board state  

## Constraints / Guardrails
- Only applies to g1, g2, and g3 glyphs  
- g3 rules require further validation  
- Neighbor counts ignore boundaries  
- Basic-flip skill handles core toggling for g1/g2  

## Output
- Updated board state with g1/g2 cells flipped per neighbor conditions  
- g3 cells follow their specific rules  
- All changes applied simultaneously using original board state
