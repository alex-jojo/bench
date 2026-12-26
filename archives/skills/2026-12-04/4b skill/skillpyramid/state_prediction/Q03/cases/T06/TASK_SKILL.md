# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with SPLIT case, based on color-specific rearrangement rules.

## Possible Strategies
1. Identify both B cards in the current queue.  
2. Verify their positions match SPLIT case (one in first half, one in second half).  
3. Apply the SPLIT rule for K3: move the left B card to the front (position 1), keep the right B card in its position.  
4. Generate the predicted queue state after the rearrangement.  

## Retrieved Lessons
- **color-based-card-rearrangement**: SPLIT case moves the left card of the key's color to the front.  
- **state-prediction-q03-h03**: For K3 (B) in SPLIT, the left B card is moved to the front.  
- **state-prediction-q03-h19**: SPLIT case for K3 involves moving the left B card to the front while keeping the right card in its position.  

## Execution Checklist
1. **Locate B cards**: Check the current queue for both B cards.  
   - Current queue: R90 B63 G42 R75 G83 B60.  
   - B cards are at positions 2 (B63) and 6 (B60).  

2. **Verify SPLIT case**: Confirm one B card is in the first half (positions 1–3), the other in the second half (positions 4–6).  
   - B63 (position 2) is in the first half.  
   - B60 (position 6) is in the second half.  

3. **Apply SPLIT rule for K3**:  
   - Move the left B card (B63 at position 2) to the front (position 1).  
   - Keep the right B card (B60 at position 6) in its position.  

4. **Generate predicted queue**:  
   - New queue: B63 R90 G42 R75 G83 B60.  

## Cautions
- The same key and case always use the same rearrangement rule.  
- Pressing K3 consumes one action even if the queue remains unchanged.  
- If the goal state is not achieved within the budget, the reward remains 0.  
- Current observations and environment feedback always override this skill.