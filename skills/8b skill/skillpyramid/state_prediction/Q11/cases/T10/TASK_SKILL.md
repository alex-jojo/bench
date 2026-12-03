# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (color B) with a BOTH_RIGHT position case, applying color-position-swap rules.

## Possible Strategies
1. Verify the position case is BOTH_RIGHT for color B.
2. Execute color-position-swap for B cards based on the position state.
3. Predict the resulting queue configuration using the rearrangement rules.

## Retrieved Lessons
- **color-position-swap**: Move both B cards to the left half (positions 1–3) when in BOTH_RIGHT state, maintaining their original order.
- **state-prediction-q11-h16**: K3 (B) in BOTH_RIGHT case moves both cards to the left half.
- **state-prediction-q11-h06**: Delegate to color-position-swap for position-based rearrangement.

## Execution Checklist
1. **Verify Position Case**: Confirm B cards are in positions 4–6 (BOTH_RIGHT).  
   - Current queue: B67 (position 5), B98 (position 6) → BOTH_RIGHT.  
2. **Execute Rearrangement**:  
   - Move B67 and B98 to the left half (positions 1–3), preserving their order.  
   - Original left half cards (R18, G62, R61) shift to positions 4–6.  
3. **Predict Result**:  
   - New queue: [B67, B98, G33, R18, G62, R61].  

## Cautions
- Ensure position case verification is accurate; incorrect assessment leads to wrong rearrangement.  
- The movement assumes no overlapping cards or simultaneous key presses.  
Current observations and environment feedback always override this skill.