# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with a BOTH_LEFT position case.

## Possible Strategies
1. Confirm both B cards are in positions 1–3 (BOTH_LEFT)
2. Apply K3's movement rule for BOTH_LEFT: swap B cards' positions
3. Generate the updated queue state

## Retrieved Lessons
- **detect-position-case-and-move**: Use position-case detection to identify BOTH_LEFT for B cards
- **state-prediction-q08-h17**: K3/B in BOTH_LEFT requires swapping B cards' positions
- **state-prediction-q08-h18**: Validate movement rules for K3/B in BOTH_LEFT case

## Execution Checklist
- **Confirm Position Case**: Verify B cards are in positions 1–3 (B25 at 1, B61 at 3)
- **Apply Movement**: Swap B cards to positions 1 and 3 (B61 at 1, B25 at 3)
- **Output Result**: Queue becomes [B61, R2, B25, G98, G14, R30]

## Cautions
- Assumes consistent movement rules for K3/B in BOTH_LEFT cases
- Requires accurate position case detection
- Movement rules may vary if queue state differs from observed patterns

Current observations and environment feedback always override this skill.