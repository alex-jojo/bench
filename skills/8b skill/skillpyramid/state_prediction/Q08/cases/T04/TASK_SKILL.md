# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with BOTH_LEFT position case.

## Possible Strategies
1. Verify B cards are in BOTH_LEFT positions (1-3)
2. Apply K3's position-case-specific card movement logic
3. Calculate new queue configuration after rearrangement

## Retrieved Lessons
- **detect-position-case-and-move**: Confirm position case classification and movement logic
- **state-prediction-q08-h17**: K3/B BOTH_LEFT requires swapping B cards
- **state-prediction-q08-h18**: Both-left B cards should be swapped

## Execution Checklist
1. **Verify Position Case**: Confirm B cards are in positions 1-3
   - Current queue: ["R45", "B67", "B75", "G89", "G59", "R25"]
   - B cards at positions 2 and 3 → BOTH_LEFT
2. **Apply Movement Rule**: Swap B cards (positions 2 and 3)
   - New positions: ["R45", "B75", "B67", "G89", "G59", "R25"]
3. **Validate Result**: Confirm queue reflects swapped B cards

## Cautions
- Assumes position-case consistency
- Requires correct initial position verification
- Movement rules are task-specific for K3/B

Current observations and environment feedback always override this skill.