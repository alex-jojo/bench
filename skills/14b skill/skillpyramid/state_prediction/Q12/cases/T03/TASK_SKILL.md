# Predict Queue After K2 Press  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the card queue state after pressing K2 (which inspects color G) when the two G cards are in positions 2 and 3 (BOTH_LEFT).  

## Possible Strategies  
1. Identify the two G cards in the queue (G91 at position 2, G68 at position 3).  
2. Determine the branch type as BOTH_LEFT.  
3. Apply the key-specific rule for K2 (G) in BOTH_LEFT.  

## Retrieved Lessons  
- **card-position-rearrangement**: Provides the foundation for determining branch types and applying rearrangement logic.  
- **state-prediction-q12-h03**: Notes that K2 (G) in BOTH_LEFT is unconfirmed but implies a rule may exist based on other keys.  

## Execution Checklist  
1. **Confirm inspection color**: K2 inspects G.  
2. **Identify G cards**: G91 (pos 2), G68 (pos 3).  
3. **Determine branch**: Both G cards in positions 2-3 → BOTH_LEFT.  
4. **Apply rule**: Based on similar patterns (e.g., K1 SPLIT swaps 2↔4, K3 BOTH_LEFT swaps 1↔3), assume K2 BOTH_LEFT swaps positions 2↔4.  
5. **Generate new queue**:  
   - Original: [R77, G91, G68, B76, B31, R51]  
   - After swap 2↔4: [R77, B76, G68, G91, B31, R51]  

## Cautions  
- The rule for K2 (G) in BOTH_LEFT is not explicitly confirmed in retrieved skills.  
- If no rule exists, the queue may remain unchanged (costing an action but no state change).  
- Always verify against a rule table if available.  

Current observations and environment feedback always override this skill.