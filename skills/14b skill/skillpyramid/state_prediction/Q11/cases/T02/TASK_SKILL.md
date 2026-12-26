# Queue Prediction for K2 Press with BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Q11 instance when pressing K2 with both G cards in the right half (positions 4-6)

## Possible Strategies
Apply the K2-specific permutation rule for the BOTH_RIGHT branch, which involves rotating the entire queue left once based on observed patterns in trajectory H02.

## Retrieved Lessons
- The rule for K2 with BOTH_RIGHT is to rotate the entire queue left once (moving the first card to the end), as demonstrated in trajectory H02 where [B81, B50, R51, G40, G35, R56] became [B50, R51, G40, G35, R56, B81].

## Execution Checklist
1. Confirm the target color (G) for K2
2. Verify both G cards are in positions 4-6 (BOTH_RIGHT case)
3. Apply the rotation: move the first card to the end of the queue
4. Validate the new queue state matches the rotation rule

## Cautions
- This rule applies specifically to K2 with BOTH_RIGHT branch
- No evidence exists for K2 with SPLIT or BOTH_LEFT branches in this context
- Always verify branch classification before applying the rule

Current observations and environment feedback always override this skill.