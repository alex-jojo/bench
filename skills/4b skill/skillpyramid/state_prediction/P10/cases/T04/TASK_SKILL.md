# Predict Board After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid, considering the clicked cell's value and neighbor transitions.

## Possible Strategies
1. Identify the clicked cell (E) and confirm its value (1).  
2. Apply g2 transition rules: flip the clicked cell's value (0↔1) and apply neighbor effects based on the glyph.  
3. Use the original board state for all calculations.  

## Retrieved Lessons
- **cell-flip-operation**: Handles cell flipping and neighbor effects for glyphs. For g2, no neighbors are affected.  
- **state-prediction-p10-h08**: Manages glyph-specific transitions, ensuring consistent application of rules.  

## Execution Checklist
1. **Locate button E**: Row 2, column 2.  
2. **Confirm clicked cell value**: Original value is 1.  
3. **Apply g2 transition**:  
   - Flip E from 1 → 0.  
   - No neighbor effects (g2 has no stencil-defined neighbors).  
4. **Update board**: Use original state (000110110) for simultaneous updates.  

## Cautions
- Ensure neighbor_table_00_01_10_11 is not applied for g2, as no neighbors are affected.  
- Verify grid boundaries and clip rules.  
- Current observations and environment feedback always override this skill.