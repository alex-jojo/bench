# Predict Queue After K1 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (blue) with a SPLIT case, where one blue card is in the left half (positions 1–3) and the other in the right half (positions 4–6).

## Possible Strategies
1. **Identify Target Cards**: Locate the two blue cards in the current queue.
2. **Determine Positional Case**: Confirm the case is SPLIT (one card in each half).
3. **Apply Rearrangement Rule**: Swap the blue cards to opposite ends of the queue (left card to front, right card to end).

## Retrieved Lessons
- **Color-Specific Key-Driven Rearrangement**: For SPLIT, swap the left card to the front and the right card to the end.
- **State-Prediction Q12-H09**: When split, left card moves to end, right card to front.

## Execution Checklist
- **Step 1**: Identify blue cards in the current queue: B71 (position 2) and B50 (position 6).
- **Step 2**: Confirm SPLIT case (one in left half, one in right half).
- **Step 3**: Swap the left blue card (B71) to position 1 and the right blue card (B50) to position 6.

## Cautions
- Same key/case always uses identical rearrangement rules.
- Queue IDs remain unchanged.
- SPLIT case requires both target colors to be in the same half after rearrangement.

Current observations and environment feedback always override this skill.