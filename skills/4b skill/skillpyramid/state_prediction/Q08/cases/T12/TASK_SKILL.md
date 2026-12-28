# Color-Position Queue Rearrangement for K1 (G) in SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) in SPLIT case by swapping split-colored cards based on observed rules.

## Possible Strategies
1. Identify G cards in the current queue
2. Determine if they are in SPLIT positions (one in left half, one in right half)
3. Apply the SPLIT rule: move the right G card to the end of the queue
4. Generate the next_state by rearranging the queue

## Retrieved Lessons
- **K1 (G) in SPLIT**: Move the right G card to the end of the queue (state-prediction-q08-h17)
- **SPLIT case handling**: Swap split-colored cards according to observed patterns (state-prediction-q08-h20)
- **Consistent rule application**: Ensure same key/case uses same rearrangement rule (color-position-queue-rearrangement)

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue
2. **Check positions**: Confirm one G card is in left half (positions 1-3), one in right half (positions 4-6)
3. **Apply SPLIT rule**: Move the right G card (position 5) to the end (position 6)
4. **Generate next_state**: Rearrange the queue by swapping the right G card with the card in position 6
5. **Validate**: Ensure the new queue matches the predicted state after K1 press

## Cautions
- Assumes consistent rule application for same key/case
- Validates split positions before rearrangement
- If cards are already in desired positions, no change is made
- Current observation overrides any pre-defined rules