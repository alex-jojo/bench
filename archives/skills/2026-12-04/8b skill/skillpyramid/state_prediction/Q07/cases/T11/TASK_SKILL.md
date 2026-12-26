# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with a BOTH_RIGHT position case.

## Possible Strategies
1. Verify G card positions match BOTH_RIGHT case.
2. Apply G-specific rearrangement rules for BOTH_RIGHT case.
3. Predict resulting queue configuration.

## Retrieved Lessons
- **color-position-case-handling**: Confirm G cards are in positions 5 and 6 (BOTH_RIGHT).
- **state-prediction-q07-h10**: For K3 (G) in SPLIT case, no change occurs. For BOTH_LEFT, move to right half.
- **state-prediction-q07-h03**: K3 (G) in BOTH_LEFT case moves cards to right half. No explicit rule for BOTH_RIGHT, but assumes consistent behavior.

## Execution Checklist
- **Verify Position Case**: Confirm G cards are at positions 5 (G4) and 6 (G24).
- **Apply Rule for BOTH_RIGHT**: No explicit rule exists for G in BOTH_RIGHT, but inferred from SPLIT (no change) and BOTH_LEFT (move to right). Assume no change due to lack of evidence for active transformation.
- **Output Result**: Queue remains unchanged as no transformation rule applies.

## Cautions
- Assumes no active transformation for G in BOTH_RIGHT due to absence of explicit rules.
- Requires verification of position case before applying rules.
- If new evidence emerges, update rules accordingly.

Current observations and environment feedback always override this skill.