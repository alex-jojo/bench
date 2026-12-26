# Color-Branch Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue state after pressing a key (K1/K2/K3) based on color-specific rules and branch classification (BOTH_LEFT/BOTH_RIGHT/SPLIT).

## Possible Strategies
1. Identify the two cards of the inspected color in the queue
2. Classify their positions into a branch (BOTH_LEFT/BOTH_RIGHT/SPLIT)
3. Apply the key-specific transformation rule for that branch

## Retrieved Lessons
- For K1 (Red) in BOTH_LEFT branch, swap the two red cards (from state-prediction-q01-h16)
- Branch classification depends on whether cards are in positions 1-3 (left), 4-6 (right), or split between halves
- Rules are consistent for the same key-branch combination across instances

## Execution Checklist
1. Confirm the inspected color for the key (K1=R, K2=B, K3=G)
2. Locate both cards of that color in the queue
3. Classify their positions:
   - BOTH_LEFT if both in positions 1-3
   - BOTH_RIGHT if both in positions 4-6
   - SPLIT if one in each half
4. Apply the transformation:
   - For K1 in BOTH_LEFT: Swap the two red cards

## Cautions
- Only applies to tested scenarios (K1 BOTH_LEFT is confirmed, other combinations may require additional rules)
- Assumes standard swap/move patterns when explicit rules are not documented
- Position indexing is 1-based (positions 1-6)

Current observations and environment feedback always override this skill.