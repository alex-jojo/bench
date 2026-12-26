# Skill: Predict Board State After Clicking Glyph g2 (Value 1)  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a cell with glyph g2 and value 1, applying glyph-specific transition rules while respecting boundary constraints.  

## Possible Strategies  
1. Verify the initial board state matches "000110110" (A=0, B=0, C=0, D=1, E=1, F=0, G=1, H=1, I=0).  
2. Confirm the clicked cell (E) has value 1 and glyph g2.  
3. Apply g2 glyph rule for value 1: toggle the clicked cell (E) and the cell to the right (F) since E is not on the right edge.  
4. Generate the new board state string by updating E and F while keeping other cells unchanged.  

## Retrieved Lessons  
- **toggle-cell-value**: Base operation to flip a cell's value (0 ↔ 1).  
- **state-prediction-p10-h18**: Glyph g2 rules specify toggling the cell and right neighbor (if not on right edge).  
- **state-prediction-p10-h11**: Ensure no unintended neighbor modifications beyond glyph-specific rules.  

## Execution Checklist  
- **Initial State Check**: Confirm "000110110" matches the board (A=0, B=0, C=0, D=1, E=1, F=0, G=1, H=1, I=0).  
- **Cell Value Verification**: Ensure cell E is 1 before applying rules.  
- **Apply Glyph Rule**:  
  - Toggle cell E (value 1 → 0).  
  - Toggle cell F (value 0 → 1) since E is not on the right edge.  
- **Boundary Handling**: Clip at board boundaries (no wrap-around).  
- **Final State Construction**: Combine updated values into "000101110" (A=0, B=0, C=0, D=1, E=0, F=1, G=1, H=1, I=0).  

## Cautions  
- Assumes glyph g2 rules for value 1 are consistent with the provided board string.  
- Requires exact boundary clipping behavior (no wrap-around).  
- No evidence of additional neighbor effects beyond specified rules.  
Current observations and environment feedback always override this skill.