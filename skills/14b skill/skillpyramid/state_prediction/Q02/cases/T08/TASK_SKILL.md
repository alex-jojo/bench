# Queue Rearrangement for K2 (G) - BOTH_LEFT  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K2 (which inspects color G) when both G cards are in the left half (positions 1–3).  

## Possible Strategies  
1. **Identify the branch**: Confirm both G cards are in positions 1–3.  
2. **Apply K2's rule for BOTH_LEFT**: Based on state-prediction-q02-h07, pressing K2 in this case has **no effect** on the queue.  

## Retrieved Lessons  
- **color-branch-rearrangement-strategy**: General framework for applying key-specific permutations based on color distribution and branch (BOTH_LEFT/SPLIT/BOTH_RIGHT).  
- **state-prediction-q02-h07**: Directly confirms that pressing K2 with G cards in the left half (BOTH_LEFT) leaves the queue unchanged.  

## Execution Checklist  
1. **Verify branch**:  
   - Locate both G cards in the current queue.  
   - Confirm both are in positions 1–3 (BOTH_LEFT).  
2. **Apply rule**:  
   - If branch is BOTH_LEFT, **do not alter the queue** (per state-prediction-q02-h07).  
3. **Output result**: Return the original queue as the new state.  

## Cautions  
- This rule applies **only** to K2 (G) - BOTH_LEFT. Other key-color-branch combinations require separate rules.  
- Conflicting rules in other skills (e.g., state-prediction-q02-h06) may suggest different behavior, but **state-prediction-q02-h07** is explicitly tied to the current instance (Q02) and has higher relevance.  
- Always validate against the **current observation** and environment feedback.  

Current observations and environment feedback always override this skill.