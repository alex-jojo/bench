# Board State Prediction for g2 Click (Value 0)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g2 glyph cell with value 0 using glyph-specific transition rules.  

## Possible Strategies  
1. Confirm the clicked cell's glyph (g2) and value (0) from the observation.  
2. Apply the g2 rule: flip the clicked cell only (no neighbor interactions).  
3. Compute the new state using the original board values.  

## Retrieved Lessons  
- **board-transition-rules-g1-g2-g3**: For g2, clicking a 0 flips the cell only. No neighbor changes occur.  

## Execution Checklist  
- **Verify Glyph**: Confirm the clicked button (A) has glyph g2.  
- **Check Value**: Ensure the clicked cell (A) is 0.  
- **Apply Rule**: Flip cell A (0 → 1). Leave all other cells unchanged.  
- **Validate State**: Ensure the new state uses the original board values (before the click) for calculations.  

## Cautions  
- No neighbor interactions occur for g2, even if the cell is on the edge (e.g., A is top-left with no neighbors).  
- The action_space is empty, so this skill provides logical prediction only.  
- Ensure the new state follows the rule of simultaneous updates using the original board.  

Current observations and environment feedback always override this skill.