# Queue Rearrangement for K1 (Green) - SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Q06 instance when pressing K1 (G) with SPLIT branch (one green card in left half, one in right half)

## Possible Strategies
Apply the K1-G-SPLIT rule from trajectory H13: swap positions 4 and 6 in the queue when green cards are split between left and right halves.

## Retrieved Lessons
- From state-prediction-q06-h13: K1-G-SPLIT triggers position 4 ↔ 6 swap (confirmed in steps 3, 5, 7)
- From key-color-branch-rearrangement-rules: Branch classification must precede permutation application

## Execution Checklist
1. Confirm inspection color for K1 is G (green)
2. Verify current queue has exactly two green cards
3. Check position case: one green in positions 1-3 (left half), one in 4-6 (right half)
4. Execute permutation: swap cards in positions 4 and 6
5. Validate new queue maintains original card IDs but with swapped positions 4 and 6

## Cautions
- This rule applies only to K1 with G color in SPLIT configuration
- No evidence for K1-G-BOTH_LEFT or K1-G-BOTH_RIGHT cases
- Always verify branch classification before applying permutation

Current observations and environment feedback always override this skill.