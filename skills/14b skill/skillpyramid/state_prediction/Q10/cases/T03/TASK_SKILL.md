# Queue Rearrangement for K2 (B) - BOTH_RIGHT  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K2 (which inspects color B) when the two B cards are in the BOTH_RIGHT configuration (positions 4-6).  

## Possible Strategies  
1. **Identify B Cards**: Locate the two B cards in the current queue.  
2. **Confirm Configuration**: Verify both B cards are in positions 4-6 (BOTH_RIGHT).  
3. **Apply K2 Rule for BOTH_RIGHT**: Move the first B card (leftmost in the right half) to position 1, shifting all other cards right by one position.  

## Retrieved Lessons  
- From **state-prediction-q10-h09**: When K2 is pressed with B in BOTH_RIGHT, the first B card (position 4) moves to position 1, and the rest of the queue shifts right.  
- From **state-prediction-q10-h04**: K2 (B) - BOTH_RIGHT cases involve moving the first B card to position 1.  

## Execution Checklist  
1. **Current Queue**: `[R98, R90, G16, B1, B57, G99]`  
2. **Locate B Cards**: B1 (position 4), B57 (position 5) → BOTH_RIGHT confirmed.  
3. **Apply Rule**:  
   - Move B1 (position 4) to position 1.  
   - Shift cards from positions 1-3 (R98, R90, G16) to positions 2-4.  
   - Retain B57 in position 5 and G99 in position 6.  
4. **Resulting Queue**: `[B1, R98, R90, G16, B57, G99]`  

## Cautions  
- The rule assumes consistent behavior for K2 (B) - BOTH_RIGHT as observed in H09.  
- If the B cards are not in positions 4-6, this rule does not apply.  
- Verify the configuration before applying the rule to avoid errors.  

Current observations and environment feedback always override this skill.