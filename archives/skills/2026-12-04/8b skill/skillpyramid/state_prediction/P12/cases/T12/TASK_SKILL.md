# Glyph Transition Prediction for g2 Click (Cell E)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g2 cell (E) with pre-click value 0, applying glyph-specific toggling rules and boundary clipping.  

## Possible Strategies  
1. Confirm the clicked cell (E) has glyph g2 and pre-click value 0.  
2. Apply g2 transition rules: toggle cell E and the cell above (B).  
3. Preserve all other cells unchanged.  
4. Clip boundary effects (not applicable here as B exists).  

## Retrieved Lessons  
- **state-prediction-p12-glyph-rules**: Use g2's 0-state rule (toggle self and above) with simultaneous updates.  
- **Boundary Handling**: Ensure no out-of-bound neighbors are toggled (e.g., cell B is valid).  

## Execution Checklist  
- **Verify Clicked Cell**: Confirm cell E is g2 with value 0 (original state: E=0).  
- **Apply Toggles**:  
  - Toggle cell E (0 → 1).  
  - Toggle cell B (1 → 0).  
- **Preserve Others**: Cells A, C, D, F, G, H, I remain unchanged.  
- **Clip Boundaries**: No action needed as all targeted cells are within bounds.  
- **Final State**: Combine changes into new board state "101111110".  

## Cautions  
- Ensure all toggles use the **original board state** (pre-click values).  
- Do not apply chained clicks or modify cells outside the transition path.  
- Validate that boundary cells (e.g., B) exist before toggling.  

Current observations and environment feedback always override this skill.