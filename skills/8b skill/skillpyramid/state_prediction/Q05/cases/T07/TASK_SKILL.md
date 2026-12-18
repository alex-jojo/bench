# Predict K1 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after applying K1's rearrangement rule for a SPLIT color case (color B) based on observed patterns.

## Possible Strategies
1. Confirm K1 inspects color B
2. Verify B cards are in SPLIT positions (one in 1-3, one in 4-6)
3. Apply K1's SPLIT case rule: move left B to position 6

## Retrieved Lessons
- For K1's SPLIT case, move the left B card to position 6 (observed in H05)
- Maintain the relative order of other cards except the moved B card

## Execution Checklist
- Confirm inspection_colors map: K1 inspects B
- Verify B card positions: B21 (position 2) and B51 (position 5) = SPLIT case
- Apply rule: move B21 from position 2 to 6
- Shift G40 (original position 6) to position 2
- Final queue: [R17, G40, R3, G26, B51, B21]

## Cautions
- Assumes consistent rule application for K1's SPLIT case
- No other cards are moved except the two B cards
- Action costs 1 press regardless of queue change

Current observations and environment feedback always override this skill.