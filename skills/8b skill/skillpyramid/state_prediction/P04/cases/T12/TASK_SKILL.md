# Glyph Transition Prediction for g2 Click (P04)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the next board state after clicking a g2 glyph cell with a known pre-click value of 1, following state-dependent neighbor toggling rules and boundary clipping.  

## Possible Strategies  
1. Confirm the clicked cell's glyph (g2) and pre-click value (1)  
2. Apply g2 transition rule: toggle cell itself and right neighbor (if within bounds)  
3. Clip changes at boundaries (no action for out-of-bounds neighbors)  
4. Generate final board state using original pre-click values  

## Retrieved Lessons  
- **state-prediction-p04-glyph-transition**: Use state-dependent neighbor toggling for g2 with boundary clipping. For g2, value=1 triggers right neighbor toggle; value=0 triggers left neighbor toggle.  

## Execution Checklist  
- **Verify glyph**: Confirm clicked cell H has glyph g2  
- **Check pre-click value**: Confirm cell H is 1 before toggle  
- **Apply g2 rule for 1**: Toggle cell H (1→0) and right neighbor I (0→1)  
- **Clip boundaries**: No further neighbors beyond column 3  
- **Simultaneous update**: Use original board state (001001010) for all calculations  
- **Output result**: New state is 001001001  

## Cautions  
- Ensure no chained clicks occur; only apply rules for the clicked cell  
- Validate boundary clipping for right neighbor (cell I is last column)  
- Double-check that all changes use the original board state (not updated values)  

Current observations and environment feedback always override this skill.