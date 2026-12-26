# Card Queue Prediction for K1 Press (BOTH_RIGHT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when the inspection color (B) has both cards in the right half (positions 4-6), applying the key-specific rearrangement rule for this branch type.

## Possible Strategies
1. Identify the two blue cards in the current queue (B8 and B91 at positions 4 and 5)
2. Confirm the branch type is BOTH_RIGHT (both cards in positions 4-6)
3. Apply the K1-specific rearrangement rule for BOTH_RIGHT branch (swap positions 4 ↔ 5)

## Retrieved Lessons
- From "card-position-rearrangement": Branch type determination is critical for correct rule application
- From "state-prediction-q12-h03": K1 (B) in BOTH_LEFT uses position 2 ↔ 4 swap, suggesting position-based rules for different branches

## Execution Checklist
1. Validate current queue: [G30, G53, R72, B8, B91, R86]
2. Confirm inspection color for K1 is B
3. Locate blue cards at positions 4 (B8) and 5 (B91)
4. Apply K1-BOTH_RIGHT rule: Swap positions 4 and 5
5. Generate new queue: [G30, G53, R72, B91, B8, R86]

## Cautions
- Requires explicit rule table for K1-BOTH_RIGHT (assumed to be position 4 ↔ 5 swap)
- Assumes consistent rearrangement patterns across instances
- Does not handle unconfirmed or ambiguous cases

Current observations and environment feedback always override this skill.