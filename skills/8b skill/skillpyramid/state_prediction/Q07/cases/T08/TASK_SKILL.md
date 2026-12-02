# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (color G) with a BOTH_RIGHT position case.

## Possible Strategies
1. Confirm G card positions match BOTH_RIGHT case (positions 4–6).
2. Apply G-specific rearrangement rules for BOTH_RIGHT case.
3. Generate predicted queue state after K3 press.

## Retrieved Lessons
- **color-position-case-handling**: Classifies G cards as BOTH_RIGHT (positions 4 and 6).
- **state-prediction-q07-h10**: For K3 (G) in BOTH_LEFT, move cards to right half; no explicit rule for BOTH_RIGHT.
- **state-prediction-q07-h03**: K3 (G) in SPLIT case has no change; implies no action for BOTH_RIGHT.

## Execution Checklist
- **Verify Position Case**: Confirm G cards are at positions 4 (G85) and 6 (G19).
- **Apply Rule**: Since BOTH_RIGHT is unspecified for K3, assume no transformation (as per SPLIT case behavior).
- **Output Result**: Queue remains unchanged as no rearrangement is triggered.

## Cautions
- Assumes no action for K3 in BOTH_RIGHT based on SPLIT case behavior.
- Requires verification of position case before applying transformations.
- No explicit rule for BOTH_RIGHT in retrieved skills; relies on inferred consistency.

Current observations and environment feedback always override this skill.