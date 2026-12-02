# Glyph Transition Prediction for g1 Click (Instance P04)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the next board state after clicking a g1 glyph cell with pre-click value 1, applying state-dependent neighbor toggling and boundary clipping rules.  

## Possible Strategies  
1. Verify the clicked cell (I) has glyph g1 and pre-click value 1.  
2. Apply g1 transition rules: toggle the cell itself and the cell to the right (if within bounds).  
3. Clip boundary interactions (no right neighbor for cell I).  
4. Generate the updated board state using the original pre-click values.  

## Retrieved Lessons  
- **state-prediction-p04-glyph-transition**:  
  - g1 toggles itself and the right neighbor (if exists) when value is 1.  
  - Boundary clipping ensures out-of-bounds neighbors are ignored.  
  - All updates use the original board state before the click.  

## Execution Checklist  
- **Verify clicked cell**: Confirm button I (row 3, column 3) has glyph g1 and pre-click value 1.  
- **Apply g1 rules**:  
  - Toggle cell I (value 1 → 0).  
  - Check right neighbor (non-existent, column 3 → clip).  
- **Generate new state**:  
  - Keep all cells unchanged except I (0 → 1).  
  - Final state: 000101010.  

## Cautions  
- Ensure no chained clicks occur; only the clicked cell's rule is applied.  
- Clip boundary interactions (cell I has no right neighbor).  
- Use the original board state (000101011) for all updates.  
- Do not modify cells outside the specified transition rules.  

Current observations and environment feedback always override this skill.