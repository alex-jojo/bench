# Glyph Transition Prediction for g2 Click (0 State)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a cell with glyph g2 that was 0 before the click, applying state-dependent toggling and boundary clipping rules.  

## Possible Strategies  
1. Verify the clicked cell (E) was 0 in the pre-click state  
2. Apply g2 transition rules: toggle itself and the cell above (D)  
3. Use the original board state for simultaneous updates  
4. Clip boundary interactions (no action for out-of-bounds cells)  

## Retrieved Lessons  
- **state-prediction-p12-glyph-rules**: For g2, clicking a 0 toggles itself and the cell above; clicking a 1 toggles only itself. Boundary cells ignore non-existent neighbors.  

## Execution Checklist  
- **Confirm pre-click state**: Verify cell E was 0 (original board: 010000011 → E=0)  
- **Apply g2 rules**:  
  - Toggle cell E (0 → 1)  
  - Toggle cell D (0 → 1, as it is directly above E)  
- **Preserve other cells**: Cells A, B, C, F, G, H, I remain unchanged  
- **Simultaneous update**: Use original board values (010000011) for all calculations  
- **Boundary check**: No cells above D (row 1, column 2), so only E and D are modified  

## Cautions  
- **No intermediate steps**: All changes must use the original board state  
- **Boundary clipping**: Cells at edges (like D) have fewer neighbors  
- **No chained effects**: Only the clicked cell's rules are applied  

Current observations and environment feedback always override this skill.