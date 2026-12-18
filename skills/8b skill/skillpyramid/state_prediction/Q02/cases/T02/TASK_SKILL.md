# Predict K1 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with a split color position case (one card in each half) for the inspected color blue (B).

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Confirm the split case (one in left half, one in right half).
3. Apply the fixed rearrangement rule for K1's split case.
4. Generate the next_state by swapping positions as per the rule.

## Retrieved Lessons
- **K1 Split Rule**: From state-prediction-q02-h08, pressing K1 on a split B case swaps positions 1 and 4, and positions 2 and 3.
- **Queue Structure**: The queue is a list of six distinct cards, with positions 1-6 from front to back.

## Execution Checklist
1. **Identify B Cards**: Locate the two B cards in the current queue.  
   - Current queue: [G42, B35, R71, R7, G2, B95]  
   - B cards are at positions 2 (B35) and 6 (B95).

2. **Confirm Split Case**:  
   - B35 is in the left half (positions 1-3), B95 is in the right half (positions 4-6).  
   - This matches the split case.

3. **Apply Rearrangement Rule**:  
   - Swap positions 1 and 4: G42 ↔ R7  
   - Swap positions 2 and 3: B35 ↔ R71  

4. **Generate Next State**:  
   - New queue: [R7, R71, B35, G42, G2, B95]

## Cautions
- Assumes the rule from state-prediction-q02-h08 applies directly.  
- No effect if the queue is already in the target state.  
- Action consumes one budget regardless of outcome.