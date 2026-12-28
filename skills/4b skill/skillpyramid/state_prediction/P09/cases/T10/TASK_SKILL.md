# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1, considering value-dependent neighbor modifications and boundary rules.

## Possible Strategies
1. Identify the clicked cell (D, row 2, column 1) and its original value (1).  
2. Apply glyph g1 rules: flip the clicked cell and its right/down neighbors.  
3. Apply boundary checks to ensure neighbors exist.  
4. Update all cells simultaneously using the original board state.  

## Retrieved Lessons
- **cell-flip-base**: Core toggling logic for the clicked cell.  
- **state-prediction-p09-h02**: Glyph-specific neighbor modifications for g1.  
- **state-prediction-p09-h07**: Delegation of g1/g2 rules to base toggling.  

## Execution Checklist
1. **Verify clicked cell**: D (row 2, column 1) has glyph g1 and original value 1.  
2. **Apply g1 rules**:  
   - Clicked cell (D) flips from 1 → 0.  
   - Right neighbor (E) flips from 0 → 1.  
   - Down neighbor (G) flips from 1 → 0.  
3. **Boundary checks**:  
   - D's right neighbor (E) exists.  
   - D's down neighbor (G) exists.  
   - No out-of-bounds neighbors.  
4. **Simultaneous updates**: Apply changes to original board state.  

## Cautions
- No executable commands available; rely on rules provided in context.  
- Ensure boundary clipping and neighbor stencil application.  
- Boundary conditions (e.g., corners) must be explicitly checked.  

Current observations and environment feedback always override this skill.