# Key-Driven Queue Rearrangement for K3 (Blue) with BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with BOTH_RIGHT case, ensuring color B cards are rearranged according to the specified case rule.

## Possible Strategies
1. Identify the two Blue cards in the current queue.  
2. Verify their positions are in the right half (positions 4–6) for BOTH_RIGHT case.  
3. Apply the rule: swap the two Blue cards with the two cards in the left half (positions 2–3).  
4. Predict the resulting queue state after rearrangement.  

## Retrieved Lessons
- **state-prediction-q11-h06**: K3 (Blue) in BOTH_RIGHT moves cards to the left half by swapping with left half cards.  
- **state-prediction-q11-h20**: Both Blue cards in right half (positions 4–6) are swapped with left half cards (positions 2–3).  
- **state-prediction-q11-h05**: Key-specific color handling (swap both cards regardless of case).  

## Execution Checklist
1. **Locate Blue cards**: Identify positions of B67 (position 5) and B98 (position 6).  
2. **Verify case**: Both cards are in positions 4–6 → BOTH_RIGHT applies.  
3. **Apply rearrangement**: Swap B67 (position 5) with G62 (position 2), and B98 (position 6) with R61 (position 3).  
4. **Predict new queue**:  
   - Positions 1–3: R18, B67, B98  
   - Positions 4–6: G33, R61, G62  

## Cautions
- Ensure accurate position checks; case rules apply regardless of initial positions.  
- Unchanged queues still count as actions.  
- If the target state is reached, the attempt ends with reward 1.  
- Unresolved cases (e.g., K3 in BOTH_RIGHT) require further evidence.  

Current observations and environment feedback always override this skill.