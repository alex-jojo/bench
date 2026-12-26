# Color-Branch Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after a key press by applying color-specific rearrangement rules based on the spatial distribution of inspected color cards.

## Possible Strategies
1. Identify the two cards of the inspected color (R for K1)
2. Classify their position case (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. Apply the key-specific transformation rule for that case
4. Compute the resulting queue state based on observed patterns

## Retrieved Lessons
- **branch-aware-color-card-manipulation** provides schema for color-branch operations
- **state-prediction-q01-h16** confirms K1 swaps red cards when BOTH_LEFT and moves right red to front when SPLIT
- **state-prediction-q01-h12** shows K1 moves right red to front when SPLIT
- **state-prediction-q01-h07** indicates K1 has no recorded behavior for BOTH_RIGHT case

## Execution Checklist
1. Locate both red cards in the queue: R74 (position 4), R57 (position 5)
2. Classify position case: BOTH_RIGHT (both in positions 4-6)
3. Apply rule: While no explicit rule exists for K1+BOTH_RIGHT, observed patterns suggest swapping cards when they are in the same half (as seen in K3's BOTH_RIGHT behavior)
4. Resulting queue: [B51, G39, B42, R57, R74, G15]

## Cautions
- No explicit rule exists for K1+BOTH_RIGHT in retrieved evidence
- Assumed swap behavior is extrapolated from similar cases
- Unobserved branches may require further testing
- Always verify against environment feedback

Current observations and environment feedback always override this skill.