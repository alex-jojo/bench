# Queue Rearrangement for K2 (Color G) - BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both green cards are in positions 4-6 (BOTH_RIGHT case) for instance Q11.

## Possible Strategies
Apply the observed rule from state-prediction-q11-h02 where pressing K2 when both G cards are in the right half swaps the first two cards in the queue.

## Retrieved Lessons
- From state-prediction-q11-h02: When both G cards are in the right half (positions 4-6), pressing K2 swaps the first two cards in the queue. This was observed in trajectory H02 where [B81, B50, R51, G40, G35, R56] became [B50, R51, G40, G35, R56, B81] after K2.

## Execution Checklist
1. Confirm both G cards are in positions 4-6 (BOTH_RIGHT case)
2. Swap the first two cards in the queue
3. Maintain all other card positions unchanged

## Cautions
- This rule is derived from a single observed case (H02) and may not account for all variations
- No explicit rule is documented for K2's BOTH_RIGHT case in the provided context
- Verify with additional observations if available

Current observations and environment feedback always override this skill.