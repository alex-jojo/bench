# Predict Queue After K2 Press (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (inspect color G) when both G cards are in the left half (positions 1–3) using position-based rearrangement rules.

## Possible Strategies
1. Confirm the inspected color (G) is in a BOTH_LEFT configuration.
2. Apply the BOTH_LEFT rearrangement rule: swap the two left-half G cards with the first two right-half cards.
3. Validate the resulting queue state.

## Retrieved Lessons
- **BOTH_LEFT Handling (state-prediction-q04-h08):** Swap left-half cards with first two right-half cards. 
- **SPLIT Case Delegation (split-case-right-to-left):** Not applicable here, as the case is BOTH_LEFT.
- **K2 Behavior (state-prediction-q04-h02):** When both G cards are in the right half, move right G to position 1 and left G to position 5. This rule does not apply here.

## Execution Checklist
1. **Verify Position Case:** Confirm both G cards are in positions 1–3 (left half).  
   - Current queue: G22 (pos1), R87 (pos2), G53 (pos3), R30 (pos4), B3 (pos5), B6 (pos6).  
   - Both G cards are in left half → BOTH_LEFT case.  

2. **Execute BOTH_LEFT Swap:**  
   - Swap left-half G cards (positions 1 and 3) with first two right-half cards (positions 4 and 5).  
   - New positions:  
     - Position 1: R30 (from pos4)  
     - Position 3: B3 (from pos5)  
     - Position 4: G22 (from pos1)  
     - Position 5: G53 (from pos3)  

3. **Final Queue Configuration:**  
   - **After K2 Press:** R30, R87, B3, G22, G53, B6  

## Cautions
- Assumes consistent behavior for BOTH_LEFT cases; no explicit rule for this exact scenario in retrieved skills.  
- The swap rule is inferred from state-prediction-q04-h08, which describes swapping left-half cards with first two right-half cards.  
- Verify the swap does not inadvertently affect other cards (e.g., R87 in pos2 remains unchanged).  
- This rule may not generalize to other instances or color/position combinations.  

Current observations and environment feedback always override this skill.