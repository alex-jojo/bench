# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a SPLIT R position case using color-position-case-handling.

## Possible Strategies
1. Verify SPLIT case for R (positions 1-3 and 4-6)
2. Execute color-specific movement rules for K2 (R)
3. Calculate resulting queue state after press

## Retrieved Lessons
- Use color-position-case-handling to classify R cards as SPLIT
- Apply split-specific movement rules for K2: move left R card to right half
- Validate transformation aligns with observed behavior in state-prediction-q07-h07

## Execution Checklist
1. **Verify Position Case**: Confirm R cards are in SPLIT configuration (positions 3 and 5)
   - Current queue: [B90, B77, R83, G36, R15, G38]
   - R cards at positions 3 (R83) and 5 (R15) → SPLIT case

2. **Execute Movement Rule**: Move left R card (position 3) to right half
   - Right half positions: 4 (G36), 5 (R15), 6 (G38)
   - Move R83 from position 3 to position 4
   - Resulting queue: [B90, B77, G36, R83, R15, G38]

3. **Verify Outcome**: Confirm transformation matches expected rules
   - New queue: [B90, B77, G36, R83, R15, G38]
   - R cards now in positions 4 and 5 (both right half)

## Cautions
- Assumes consistent rearrangement rules for K2/SPLIT case
- Requires accurate position classification
- No evidence for untested cases (e.g., K2 in BOTH_LEFT/BOTH_RIGHT)