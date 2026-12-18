# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT case for Red cards, following established rearrangement rules.

## Possible Strategies
1. Confirm Red card positions in the current queue
2. Apply K3's SPLIT case rule: move the right Red card to position 4
3. Generate the new queue order by rearranging cards

## Retrieved Lessons
- K3 (Red) SPLIT case rule: Move the right Red card to position 4 (from the retrieved skill content)

## Execution Checklist
- Verify Red cards are in SPLIT positions (one in 1-3, one in 4-6)
- Identify the right Red card (higher position number)
- Move the right Red card to position 4, shifting other cards accordingly
- Confirm the new queue order has the right Red card at position 4

## Cautions
- Assumes the rule table for K3/SPLIT is correctly applied
- Requires exact position mapping of cards in the current queue
- Actions that leave the queue unchanged still cost one action

Current observations and environment feedback always override this skill.