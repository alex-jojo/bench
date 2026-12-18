# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both Red cards are in the left half (positions 1-3) based on established rearrangement rules.

## Possible Strategies
1. Identify Red card positions in the current queue
2. Apply K3's BOTH_LEFT rule (swap Red cards)
3. Generate the new queue order

## Retrieved Lessons
- K3 (Red) BOTH_LEFT rule: Swap the two Red cards in the left half
- Red cards are always at positions 1-3 for BOTH_LEFT case
- Queue positions are numbered 1 (front) through 6 (back)

## Execution Checklist
- Verify Red cards are in positions 1-3 (current positions 2 and 3)
- Swap Red cards at positions 2 and 3
- Maintain other cards in original order
- Confirm action costs 1 press regardless of change

## Cautions
- Assumes consistent application of K3's BOTH_LEFT rule
- No effect on cards outside the left half
- Requires accurate initial observation of card positions

Current observations and environment feedback always override this skill.