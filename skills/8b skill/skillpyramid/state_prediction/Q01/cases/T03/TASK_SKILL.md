# Predict K3 Rearrangement (BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) when both Green cards are in the left half (positions 1-3) based on standardized rearrangement rules.

## Possible Strategies
1. Confirm inspected color (G) and position case (BOTH_LEFT)
2. Apply K3's rearrangement rule for BOTH_LEFT case: move leftmost G card to end
3. Calculate new queue state after applying the rule

## Retrieved Lessons
- From rearrangement-rules-for-keys-k1-k2-k3: K3 (Green) in BOTH_LEFT case requires moving the leftmost G card to the end of the queue.

## Execution Checklist
- Verify inspected color is G and position case is BOTH_LEFT
- Identify leftmost G card in positions 1-3
- Remove leftmost G card and append it to the end of the queue
- Confirm new queue order matches expected rearrangement

## Cautions
- Assumes rule table patterns from retrieved skill; actual outcome depends on specific rearrangement implementation
- Only applies to BOTH_LEFT case for K3; other cases require different rules
- Actions are applied to the entire queue, not individual cards

Current observations and environment feedback always override this skill.