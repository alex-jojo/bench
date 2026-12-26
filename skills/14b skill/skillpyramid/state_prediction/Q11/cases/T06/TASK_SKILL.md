# Queue Prediction for K1 Press with Split R Cards

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Q11 instance when pressing K1 with R cards in split positions (one in left half, one in right half)

## Possible Strategies
Apply the permutation rule for K1/SPLIT observed in trajectory H14: 
- Move the card from position 3 to position 1
- Move the left R (position 1) to position 2
- Move the right R (position 6) to position 3
- Move the card from position 2 to position 6
- Maintain positions 4 and 5 unchanged

## Retrieved Lessons
- From state-prediction-q11-h14: Observed that pressing K1 with split R cards results in specific position swaps (positions 1→2, 6→3, 3→1, 2→6)
- From state-prediction-q11-h12: Confirmed similar pattern for K1/SPLIT with different card configurations
- From q11-key-branch-permutation-logic: Emphasized that key-branch permutation rules are consistent within an instance

## Execution Checklist
1. Verify current queue: R36 G96 B30 G46 B70 R42
2. Confirm R cards are in positions 1 and 6 (split case)
3. Apply permutation rule:
   - New position 1: Original position 3 (B30)
   - New position 2: Original position 1 (R36)
   - New position 3: Original position 6 (R42)
   - New position 6: Original position 2 (G96)
   - Maintain positions 4 (G46) and 5 (B70) unchanged
4. Construct new queue: [B30, R36, R42, G46, B70, G96]

## Cautions
- This rule applies specifically to K1/SPLIT in Q11 instance
- No evidence for K1/SPLIT in other instances or different card configurations
- If environment feedback contradicts this prediction, re-evaluate using current observation

Current observations and environment feedback always override this skill.