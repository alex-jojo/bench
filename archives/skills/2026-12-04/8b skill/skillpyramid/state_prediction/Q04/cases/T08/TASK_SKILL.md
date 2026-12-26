# Predict Queue After K1 (Both Left)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color R) when both cards of the inspected color are in the left half (BOTH_LEFT configuration).

## Possible Strategies
- Confirm the inspected color (R) is in BOTH_LEFT configuration
- Apply position-dependent swap pattern for K1's color within the left half
- Predict queue state after press using observed rules

## Retrieved Lessons
- **BOTH_LEFT Handling**: When both cards of the inspected color are in the left half (positions 1–3), pressing the key swaps the two cards within their half (state-prediction-q04-h12).
- **Consistent Behavior**: The same key and case always use the same rearrangement rule (state-prediction-q04-h08).
- **Verification**: Ensure the two inspected color cards swap positions within the left half (state-prediction-q04-h12).

## Execution Checklist
1. **Confirm Configuration**: Verify both R cards are in positions 1–3 (left half).  
   - Current queue: R41 (pos 1), R73 (pos 2), B78 (pos 3), B69 (pos 4), G74 (pos 5), G8 (pos 6).  
   - Both R cards are in positions 1 and 2 (BOTH_LEFT).

2. **Apply Swap Rule**: Swap the two R cards within the left half.  
   - Before: Positions 1 (R41) and 2 (R73).  
   - After: Swap positions 1 and 2 → R73 (pos 1), R41 (pos 2).

3. **Adjust Queue**: Maintain other cards in their original positions.  
   - Final queue: [R73, R41, B78, B69, G74, G8].

## Cautions
- Only applicable to BOTH_LEFT configurations; does not handle SPLIT or BOTH_RIGHT cases.
- Assumes consistent behavior across keys and colors as observed in trajectories.
- If the queue remains unchanged, the action still costs one budget.