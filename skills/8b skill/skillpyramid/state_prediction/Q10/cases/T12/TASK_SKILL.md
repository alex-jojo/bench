# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (B) with a SPLIT case, applying key-specific rearrangement rules.

## Possible Strategies
1. Identify the positions of both B cards in the current queue.
2. Confirm the SPLIT case (one card in left half, one in right half).
3. Apply K2's SPLIT case rearrangement rule from the shared position-case detection logic.
4. Generate the next_state by reordering cards according to the rule.

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: Detects cases and applies key-specific rules for K2/B SPLIT.
- **state-prediction-q10-h07**: Uses shared logic for K2/B rearrangement.
- **state-prediction-q10-h11**: Applies position-case detection to K2 actions.

## Execution Checklist
1. **Identify B Card Positions**:  
   - Current queue: [R93, B96, G52, G9, B50, R68]  
   - B cards at positions 2 (B96) and 5 (B50) → SPLIT case confirmed.

2. **Apply K2 SPLIT Rule**:  
   - **Rule**: Move left B (B96) to position 2, right B (B50) to position 5.  
   - Both cards are already in their target positions → No change required.

3. **Generate next_state**:  
   - Queue remains unchanged: [R93, B96, G52, G9, B50, R68].

## Cautions
- Assumes the shared rule table for K2/SPLIT is consistent within the instance.
- No change in queue for this case, but the action still costs one budget.
- Verify rule consistency if unexpected behavior occurs.