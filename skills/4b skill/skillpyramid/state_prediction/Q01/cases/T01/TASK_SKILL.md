# Predict G Color Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with case BOTH_RIGHT, applying color-specific position-based rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.  
2. Determine their positions (BOTH_RIGHT case).  
3. Apply the rule that BOTH_RIGHT leaves the cards unchanged.  
4. Output the queue with G cards in their original positions.

## Retrieved Lessons
- **color-specific-position-based-rearrangement**: Rearrangement depends on the case (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- **state-prediction-q01-h08**: BOTH_RIGHT case leaves cards unchanged.  
- **state-prediction-q01-h12**: Pressing K3 swaps G cards regardless of position, but this conflicts with h08.  

## Execution Checklist
- **Identify G cards**: G28 (position 4) and G26 (position 5).  
- **Case check**: Both in positions 4–6 → BOTH_RIGHT.  
- **Apply rule**: Leave G cards unchanged.  
- **Output queue**: [B87, R27, B53, G28, G26, R85].  

## Cautions
- Assumes the case rule applies consistently.  
- Conflicts between h08 (leave unchanged) and h12 (swap) may require further validation.  
- Current observation confirms the case is BOTH_RIGHT, so no action is needed.  

Current observations and environment feedback always override this skill.