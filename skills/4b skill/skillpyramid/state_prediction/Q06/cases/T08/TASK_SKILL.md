# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G in SPLIT case by applying standardized rearrangement rules.

## Possible Strategies
1. Identify the positions of both G cards in the current queue
2. Verify the SPLIT case condition (one G in first half, one in second)
3. Apply the rearrangement rule for K1 in SPLIT case: move the second-half G card to the end of the queue

## Retrieved Lessons
- card-rearrangement-based-on-branch: Use standardized rules for key-color-branch combinations
- state-prediction-q06-h12: K1 in SPLIT case moves second-half G card to end

## Execution Checklist
1. Locate both G cards in current queue: 
   - G34 in position 3 (first half)
   - G52 in position 4 (second half)
2. Confirm SPLIT case: one G in first half (positions 1-3), one in second half (positions 4-6)
3. Execute rearrangement: move G52 from position 4 to position 6
4. Maintain 6 distinct cards in the queue
5. Verify new queue order: [B37, B17, G34, R92, R41, G52]

## Cautions
- Ensure case classification is accurate (SPLIT vs BOTH_LEFT/BOTH_RIGHT)
- Avoid unintended card swaps beyond the specified rule
- Current observations and environment feedback always override this skill