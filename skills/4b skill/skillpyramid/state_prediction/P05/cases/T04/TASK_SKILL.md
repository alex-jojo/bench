# Predict G2 Click Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 0-valued cell, applying glyph-specific transition rules and neighbor modifications.

## Possible Strategies
1. Confirm the clicked cell's glyph is g2.  
2. Verify the clicked cell's original value is 0.  
3. Apply g2 transition rules: flip the clicked cell from 0→1 with no neighbor changes.  
4. Update the board state using the original configuration.  

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Glyph-specific rules for g2: flipping the clicked cell (0→1) with no neighbor modifications.  
- **neighbor_table_00_01_10_11**: No neighbor changes required for g2 on 0.  

## Execution Checklist
- Confirm the clicked cell is A (row 1, column 1) with glyph g2.  
- Verify the original value of A is 0.  
- Flip A from 0→1.  
- Leave all other cells unchanged.  
- Output the updated board state.  

## Cautions
- No neighbor changes are applied for g2 on 0.  
- Ensure the board is updated simultaneously using the original state.  
- Do not chain clicks or apply unintended side effects.  

Current observations and environment feedback always override this skill.