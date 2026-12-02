# Color-Position-Based Rearrangement for Split Blue Cards

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (blue) when blue cards are in a split positional state (one in first half, one in second half).

## Possible Strategies
1. Identify both blue cards in the current queue
2. Confirm split positional state (one card in positions 1-3, one in 4-6)
3. Apply standardized split rearrangement rule for blue cards:
   - Swap the two blue cards between halves
   - Move the left-half blue card to the right half (position 5)
   - Move the right-half blue card to the left half (position 2)
4. Predict the new queue configuration after K1 press

## Retrieved Lessons
- **color-position-rearrangement**: Split cases require swapping cards between halves
- **state-prediction-q05-h20**: Split positional state triggers a swap between halves
- **state-prediction-q05-h13**: Split configurations move cards to positions 2 and 5 for all colors

## Execution Checklist
1. **Identify blue cards**: Locate both blue cards in the current queue
   - Current queue: [R70, G82, B64, B87, G76, R31]
   - Blue cards: B64 (position 3), B87 (position 4)
2. **Confirm split case**: Verify one card in first half (positions 1-3), one in second half (positions 4-6)
   - B64 in position 3 (left half), B87 in position 4 (right half) → SPLIT
3. **Apply split rearrangement**:
   - Move B64 (left half) to position 2
   - Move B87 (right half) to position 5
4. **Predict new queue**:
   - Position 2: B64
   - Position 5: B87
   - Remaining cards stay in original positions
   - Final queue: [R70, B64, G82, G76, B87, R31]

## Cautions
- Ensure consistent application of split rearrangement rules for identical key-color pairs
- Verify split case before applying rules
- The action costs one action regardless of queue change
- This prediction assumes standardized behavior for split cases across all instances