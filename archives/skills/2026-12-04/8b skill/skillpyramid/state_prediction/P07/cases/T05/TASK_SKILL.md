# Predict Board State After G2 Click  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g2 glyph cell, applying glyph-specific transition rules based on the cell's pre-click value.  

## Possible Strategies  
1. Verify the clicked cell's initial value (0/1) using the board state  
2. Execute glyph-specific transition rules for g2:  
   - If value was 0: Toggle the cell to the right  
   - If value was 1: Toggle the cell below  
3. Apply changes simultaneously using the original board state  
4. Clip boundary changes and maintain other cells unchanged  

## Retrieved Lessons  
- **toggle-cell-state**: Base state inversion for clicked cells  
- **state-prediction-p07-h08**: Glyph-specific rules for g2 (toggle below for 1, right for 0)  
- **state-prediction-p07-h19**: Glyph transition rules for g1/g2/g3 using base toggle  

## Execution Checklist  
1. **Verify initial state**: Confirm clicked cell (A) value is 1  
2. **Toggle clicked cell**: Change A from 1 → 0  
3. **Apply g2 rule for 1**: Toggle cell below (D) from 1 → 0  
4. **Maintain other cells**: Keep B, C, E, F, G, H, I unchanged  
5. **Clip boundaries**: No edge effects for this configuration  
6. **Final state**: A=0, D=0; others unchanged (010010010)  

## Cautions  
- Transition rules depend on original cell state (0/1) before click  
- Neighboring cell effects vary by glyph type (g2 toggles below for 1)  
- No action space available for execution - only prediction logic  
- Ensure all changes apply simultaneously using pre-click state  

Current observations and environment feedback always override this skill.