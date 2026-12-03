# Glyph-Specific Toggle Rules for g2 Clicks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the post-click board state when interacting with a 3x3 grid containing glyph g2, applying value-dependent adjacency toggles and boundary constraints.  

## Possible Strategies  
1. Verify the clicked cell's value (0/1) from the initial board state  
2. Apply g2's state-dependent toggle rules:  
   - If value is 1: Toggle itself and the down neighbor (if within bounds)  
3. Maintain simultaneous state updates using the original board configuration  
4. Clip toggles at board boundaries (e.g., no down neighbor for row 3)  

## Retrieved Lessons  
- **state-prediction-p09-glyph-toggle**: Unified rules for g1/g2/g3 with state-based adjacency logic. Specifically:  
  - g2 value 1 → toggle itself and down neighbor  
  - All toggles apply to the original board state  
  - Boundary cells ignore non-existent neighbors  

## Execution Checklist  
- **Input Validation**: Confirm initial board state is 9-character string (e.g., "110101011")  
- **Cell Identification**: Locate clicked cell (F = row 2, column 3)  
- **Value Check**: Verify clicked cell value is 1 (as specified)  
- **Toggle Application**:  
  - Toggle cell F (value 1 → 0)  
  - Toggle down neighbor I (value 1 → 0)  
- **Boundary Handling**: No additional neighbors for cell I (row 3, column 3)  
- **State Update**: Keep all other cells unchanged (A=1, B=1, C=0, D=1, E=0, G=0, H=1)  

## Cautions  
- Requires exact initial board state input (9-character string)  
- Assumes transition rules apply to the original state, not intermediate changes  
- No executable actions available in current context  
- Corner cells (like I) toggle fewer neighbors due to boundary constraints  

Current observations and environment feedback always override this skill.