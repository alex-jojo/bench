# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (Green) with both G cards in the left half (BOTH_LEFT case).

## Possible Strategies
1. **Verify Position Case**: Confirm both G cards are in positions 1–3 (BOTH_LEFT).
2. **Apply Rearrangement Rule**: Move both G cards to the right half (positions 4–6) while maintaining their original order.
3. **Predict Result**: Calculate the new queue state after the rearrangement.

## Retrieved Lessons
- **color-position-swap**: Move both cards to the right half for BOTH_LEFT case.
- **state-prediction-q11-h16**: K2 (G) in BOTH_LEFT triggers movement to the right half.
- **state-prediction-q11-h06**: Delegate to color-position-swap for position-based rearrangement.

## Execution Checklist
1. **Confirm G Card Positions**:  
   - Current queue: `["R59", "G45", "G92", "B94", "R30", "B36"]`  
   - G cards are at positions 2 and 3 (BOTH_LEFT).  

2. **Execute Rearrangement**:  
   - Move G45 (position 2) and G92 (position 3) to the right half (positions 4 and 5).  
   - Maintain their original order: G45 → position 4, G92 → position 5.  

3. **Update Queue**:  
   - New queue: `["R59", "B94", "R30", "G45", "G92", "B36"]`  
   - Existing right-half cards (B94, R30, B36) shift left to fill positions 2, 3, and 6.  

## Cautions
- Assumes consistent application of color-position-swap for K2/G in BOTH_LEFT case.  
- No effect if position case differs (e.g., SPLIT or BOTH_RIGHT).  
- Verify the movement aligns with observed rules from `state-prediction-q11-h16`.  

Current observations and environment feedback always override this skill.