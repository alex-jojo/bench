# Predict Queue After Pressing K2 with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a SPLIT case, rearranging B cards based on the case rule.

## Possible Strategies
1. **Identify B Cards**: Locate both B cards in the current queue.
2. **Determine Case**: Confirm the case is SPLIT (one card in each half).
3. **Apply SPLIT Rule**: Move the left B card to the right half, and the right B card to the left half if applicable.
4. **Generate Prediction**: Output the resulting queue after applying the rule.

## Retrieved Lessons
- **"state-prediction-q10-h16"**: SPLIT case rule moves the left card to the right half.
- **"state-prediction-q10-h04"**: Key press swaps the two cards of the assigned color, with adjustments based on position.

## Execution Checklist
1. **Locate B Cards**: Current queue is [B26, G93, R22, G47, R78, B62]. B cards are at positions 1 (B26) and 6 (B62).
2. **Confirm SPLIT Case**: One B in left half (position 1), one in right half (position 6).
3. **Apply SPLIT Rule**: 
   - Move left B (position 1) to the right half.
   - Move right B (position 6) to the left half.
4. **Predict Queue**: After rearrangement, the queue becomes [G93, R22, G47, B26, R78, B62].

## Cautions
- Assumes the same key/case rule applies consistently.
- May require adjustment if environment feedback contradicts expected behavior.
- If the B cards are already in the correct half, no change occurs.