# State Transition Prediction for Glyph g2 on Cell E

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g2 on cell E (row 2, column 2) with the initial state "010000011" and the clicked cell value 0.

## Possible Strategies
1. Identify the clicked cell (E) and confirm its glyph (g2).  
2. Verify the clicked cell's value (0) and apply the core flip operation.  
3. Apply glyph-specific neighbor rules for g2 when the cell is 0: flip the up neighbor (cell D/B).  
4. Compute the final board state using the original values and rules.  

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's state (0 ↔ 1).  
- **state-prediction-p12-h20**: Defines glyph-specific rules for g2: when the cell is 0, flip the up neighbor.  
- **state-prediction-p12-h08**: Uses neighbor_table_00_01_10_11 to calculate neighbor effects based on original values.  

## Execution Checklist
1. **Confirm clicked cell**: E (row 2, column 2) has glyph g2 and original value 0.  
2. **Apply core flip**: Toggle E from 0 → 1.  
3. **Apply glyph-specific neighbor rule**:  
   - For g2 and cell value 0, flip the up neighbor (cell D/B).  
   - Original value of D/B is 1 → flip to 0.  
4. **Simultaneously update board**:  
   - Original board: A(0), B(1), C(0), D(0), E(0), F(0), G(1), H(1), I(1).  
   - After changes: A(0), B(0), C(0), D(0), E(1), F(0), G(1), H(1), I(1).  

## Cautions
- Assumes the stencil for g2 affects only the up neighbor (as per glyph-specific rules).  
- Boundary conditions (e.g., no up neighbor) are ignored.  
- The final board state is computed using the original values before any changes.  
- If the glyph's rule table differs, the neighbor effects may vary.  
Current observations and environment feedback always override this skill.