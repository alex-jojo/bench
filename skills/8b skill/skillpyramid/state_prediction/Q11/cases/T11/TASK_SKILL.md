# K3 Rearrangement for BOTH_LEFT Position Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue transformation after pressing K3 (Blue) when both blue cards are in the left half (positions 1-3).

## Possible Strategies
1. Identify the positions of both blue cards in the current queue.
2. Apply the K3/BOTH_LEFT rule: Move the leftmost blue card to position 4 while keeping the right blue card in its original position.
3. Generate the next_state by reordering the queue according to the rule.

## Retrieved Lessons
- **K3/BOTH_LEFT Rule**: Move the first blue card (leftmost in the left half) to position 4. The second blue card remains in its original position (validated from state-prediction-q11-h05 and state-prediction-q11-h03).
- **Consistent Application**: The same key and case always use the same rearrangement rule (as per position-based-card-rearrangement-q11).

## Execution Checklist
1. **Identify Blue Positions**: In the current queue `[B21, R55, B71, G74, G94, R82]`, blue cards are at positions 1 (B21) and 3 (B71).
2. **Apply Rule**: Move B21 (position 1) to position 4. B71 (position 3) remains unchanged.
3. **Generate next_state**: 
   - Position 1: R55 (original position 2)
   - Position 2: B71 (original position 3)
   - Position 3: G74 (original position 4)
   - Position 4: B21 (moved from position 1)
   - Position 5: G94 (original position 5)
   - Position 6: R82 (original position 6)
   - Resulting queue: `[R55, B71, G74, B21, G94, R82]`

## Cautions
- Assumes the rule applies consistently for K3/BOTH_LEFT. Verify positions before applying.
- If the queue remains unchanged, the action still costs one budget unit.
Current observations and environment feedback always override this skill.