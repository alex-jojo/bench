# State Prediction for P05-H04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific state transitions for g1 on cell B (row 1, column 2) with initial value 0, updating the board according to the rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (0).  
2. Apply g1 rules: flip the clicked cell to 1 and flip the down neighbor (E) to 0.  
3. Update all cells simultaneously using the original board state.  

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: g1 rules: flip clicked cell (0→1) and down neighbor (1→0).  
- **state-prediction-p05-h01**: Shared rules for consistency and boundary checks.  

## Execution Checklist
- Confirm clicked cell is B (glyph g1, value 0).  
- Flip B to 1.  
- Flip down neighbor E (original 1) to 0.  
- Clip at boundaries (no other neighbors affected).  
- Apply changes simultaneously using original board state.  

## Cautions
- Only apply neighbor changes if the neighbor exists.  
- Do not chain clicks or modify cells beyond defined rules.  
- Verify final state matches expected transitions.  

Current observations and environment feedback always override this skill.