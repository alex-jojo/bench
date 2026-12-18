# Predict K2 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K2's rearrangement rule for BOTH_RIGHT case to predict the new queue state after pressing the key.

## Possible Strategies
1. Confirm red cards are in positions 4-6 (BOTH_RIGHT)
2. Execute K2's rule: swap right R with left half's last card
3. Generate next_state by applying the swap to original queue order

## Retrieved Lessons
- From rearrangement-rules-for-keys-k1-k2-k3: K2/BOTH_RIGHT specifically requires swapping the right R (position 6) with the left half's last card (position 3)

## Execution Checklist
- Verify red cards are in positions 4-6: Current queue has R19 (pos4) and R38 (pos6)
- Identify right R (R38 at pos6) and left half's last card (B12 at pos3)
- Swap positions 3 and 6: [G9, B76, R38, R19, G87, B12]
- Confirm action costs 1 press regardless of change

## Cautions
- Assumes rule table is available for K2/BOTH_RIGHT
- Requires valid queue state input
- Unobserved cases may behave differently

Current observations and environment feedback always override this skill.