# Predict Queue After Color-Based Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and case BOTH_LEFT, following color-position-based rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.  
2. Determine their positions (BOTH_LEFT: both in positions 1–3).  
3. Apply the rule for K1 (G) with BOTH_LEFT: move the right G card to position 6.  
4. Compute the new queue state after the press.  

## Retrieved Lessons
- **K1 (G) - BOTH_LEFT**: Move the right G card to position 6 (as observed in trajectory H10).  
- **Queue ID remains unchanged**: Card IDs stay the same, but positions shift based on rules.  
- **Same key and case use same rule**: Consistency in rearrangement logic is critical.  

## Execution Checklist
1. **Locate G cards**: Check current queue for two G cards (G90 and G94 in this case).  
2. **Check positions**: Confirm both G cards are in positions 1–3 (BOTH_LEFT).  
3. **Apply rule**: Move the right G card (position 3: G94) to position 6.  
4. **Adjust other cards**: Shift cards after position 3 to maintain six distinct cards.  
   - New queue: [G90, B66, R16, B78, R9, G94].  

## Cautions
- **Same key/case rule**: Ensure consistency in rearrangement logic for K1 and BOTH_LEFT.  
- **Action cost**: Pressing K1 costs one action even if the queue remains unchanged.  
- **Queue integrity**: Always verify that all six cards are present and distinct after rearrangement.  

Current observations and environment feedback always override this skill.