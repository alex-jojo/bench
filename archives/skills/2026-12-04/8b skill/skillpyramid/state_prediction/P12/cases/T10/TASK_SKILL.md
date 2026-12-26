# Glyph Transition Rule Application for g3 (0 State)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Apply g3 glyph transition rules to predict the board state after clicking a cell with value 0, using simultaneous updates and boundary clipping.  

## Possible Strategies  
1. Confirm the clicked cell (H) has glyph g3 and pre-click value 0.  
2. Apply g3 rule for 0 state: toggle only the clicked cell.  
3. Preserve all other cells from the original board state.  

## Retrieved Lessons  
- **state-prediction-p12-glyph-rules**: g3 0-state toggles only the clicked cell; no neighbor interactions. Boundary clipping ensures no invalid cell references.  

## Execution Checklist  
- **Verify clicked cell**: Confirm H is g3 with pre-click value 0 (original board: 010010001).  
- **Apply rule**: Toggle H (0 → 1) using original board values.  
- **Preserve others**: Keep A=0, B=1, C=0, D=0, E=1, F=0, G=0, I=1 unchanged.  
- **Output result**: New board state is 010010011.  

## Cautions  
- No neighbor toggles occur for g3 0-state.  
- Ensure all changes use the original board state (not updated values).  
- Boundary clipping is automatic—no invalid cell references.  

Current observations and environment feedback always override this skill.