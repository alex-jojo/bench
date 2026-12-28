# State Prediction for P05-H07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the next board state after clicking a specific glyph (g3) on a 3x3 grid, applying glyph-specific transition rules to update the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell (E) and its original value (0).  
2. Retrieve transition rules for glyph g3.  
3. Apply rules to update the clicked cell and affected neighbors.  
4. Compute the new board state using the original board values.  

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines glyph-specific transitions (g3 flips the clicked cell and right neighbor).  
- **state-prediction-p05-h01**: Ensures consistent application of shared rules for consistency.  

## Execution Checklist
1. **Confirm the clicked cell (E)**:  
   - Glyph: g3  
   - Original value: 0  
2. **Apply g3 rules**:  
   - If cell is 0: Flip it to 1 and flip the right neighbor (F) to 1.  
   - If cell is 1: Flip it to 0 with no neighbor changes.  
3. **Update neighbors**:  
   - Right neighbor (F) is flipped from 1 → 0.  
4. **Generate new board state**:  
   - Original state: 111101101 → New state: 111110101.  

## Cautions
- Ensure neighbor checks clip at board boundaries (e.g., no out-of-bounds neighbors).  
- Rules apply independently of the goal or remaining clicks.  
- No chained clicks or unintended side effects.  
- Verify that the new state matches the expected pattern after applying all rules simultaneously.  

Current observations and environment feedback always override this skill.