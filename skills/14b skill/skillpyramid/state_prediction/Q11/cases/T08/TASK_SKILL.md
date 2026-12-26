# Key-Branch Permutation Logic for Q11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Q11 instance based on key-branch permutation rules

## Possible Strategies
Apply key-specific rearrangement rules based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color's cards. Use the most specific rules from observed trajectories.

## Retrieved Lessons
- **q11-key-branch-permutation-logic**: Provides high-level pattern for key-branch permutation in Q11 instance
- **state-prediction-q11-h14**: Confirms K1 with SPLIT moves left R to position 2, right R to position 3, and shifts position 3's card to position 1
- **state-prediction-q11-h02**: Indicates K1 with SPLIT may involve rotating the left half (positions 1-3)
- **state-prediction-q11-h12**: Suggests K1 with SPLIT involves rotating the first three positions (1→2→3→1)

## Execution Checklist
1. Identify both R cards in the current queue: R15 (position 3) and R29 (position 6)
2. Confirm SPLIT case (cards in different halves)
3. Apply K1 SPLIT rule from h14:
   - Move left R (position 3) to position 2
   - Move right R (position 6) to position 3
   - Shift position 3's original card (R15) to position 1
4. Maintain positions 4-6 as-is: B46, B5, R29

## Cautions
- Rule for K1 with SPLIT is partially ambiguous across trajectories
- No explicit rule table provided for all key-case permutations
- Verify branch classification before applying rules
- Ensure card IDs remain unique in the final queue

Current observations and environment feedback always override this skill.