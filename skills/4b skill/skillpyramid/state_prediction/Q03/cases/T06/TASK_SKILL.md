# Color-Based Queue Rearrangement (K3 Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with SPLIT case when two B cards are split between the first and second halves of the queue.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Confirm they are in split positions (one in first half, one in second half).
3. Apply the K3 SPLIT rearrangement rule: swap the left B card with the fifth card (position 5).
4. Generate the new queue state by performing the swap.

## Retrieved Lessons
- **color-based-queue-manipulation-pattern**: SPLIT case requires swapping the left B card with the fifth card.
- **key-press-rearrangement-color-queue-pattern**: K3 (B) in SPLIT case swaps the left B with the fifth card.
- **state-prediction-q03-h09**: K3 (B) in SPLIT case swaps left B with fifth card (e.g., B68 ↔ G83).

## Execution Checklist
1. **Locate B cards**: Check positions of both B cards in the current queue.
2. **Verify split case**: Confirm one B is in positions 1–3, the other in 4–6.
3. **Apply swap**: Swap the left B card (in first half) with the card in position 5.
4. **Generate new queue**: Rearrange the queue with the swapped B cards, preserving other card order.

## Cautions
- Assumes the split case rule (swap left B with fifth card) is consistent.
- If environment feedback contradicts expected outcome, adjust the rule (e.g., different swap target).
- The same key and case always use the same rearrangement rule.

Current observations and environment feedback always override this skill.