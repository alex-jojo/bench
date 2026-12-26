# Key-Branch Permutation Logic for Q11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue permutations in Q11 instance when pressing K2 with color G in BOTH_LEFT branch

## Possible Strategies
Identify the two G cards in positions 1-3, apply the K2-BOTH_LEFT permutation rule from observed trajectories, and generate the new queue state.

## Retrieved Lessons
- **state-prediction-q11-h12**: Confirmed K2-BOTH_LEFT rule involves moving first G to position 2, second G to position 4, and first card to last position.
- **state-prediction-q11-h14**: Observed K2-BOTH_LEFT swaps positions 1-6 and 2-5 (verified in trajectory H14 step 1).
- **state-prediction-q11-h02**: Provides general framework for key-branch permutation logic.

## Execution Checklist
1. Verify current queue: [R59, G45, G92, B94, R30, B36]
2. Confirm inspection color for K2 is G
3. Identify G cards at positions 2 and 3 (BOTH_LEFT case)
4. Apply K2-BOTH_LEFT permutation rule:
   - Swap positions 1 and 6 (R59 ↔ B36)
   - Swap positions 2 and 5 (G45 ↔ R30)
5. Generate new queue: [B36, R30, G92, B94, G45, R59]

## Cautions
- The rule for K2-BOTH_LEFT was derived from trajectory H14 and H12, but may require verification in new scenarios.
- Ensure the permutation rule is consistently applied based on the initial branch classification (BOTH_LEFT) before any state change.
- The resulting queue may transition to a different branch (SPLIT) after the operation, but this is an expected outcome of the rule.

Current observations and environment feedback always override this skill.