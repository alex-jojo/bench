# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for permutation-based card queue after pressing K1 (G) with confirmed BOTH_LEFT branch classification

## Possible Strategies
1. Confirm inspection color (G) and branch classification (BOTH_LEFT) for K1
2. Apply key-specific permutation rule for K1 with BOTH_LEFT branch
3. Compute resulting queue state

## Retrieved Lessons
- From "inspect-color-determine-branch-for-permutation": Confirmed branch classification methodology for color inspection
- From "state-prediction-q03-h07" and "state-prediction-q03-h14": K1 with BOTH_LEFT branch swaps positions 1 and 5

## Execution Checklist
1. Verify inspection color for K1 is G (green)
2. Confirm green cards are in positions 1-3 (BOTH_LEFT)
3. Swap cards in positions 1 and 5 of the current queue:
   - Original queue: [B13, G88, G35, R22, R23, B93]
   - After swap: [R23, G88, G35, R22, B13, B93]

## Cautions
- Only applies to K1 with confirmed BOTH_LEFT branch classification
- Requires explicit rule tables for key-branch permutations
- May fail without known rearrangement patterns for untested branches

Current observations and environment feedback always override this skill.