# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with position case BOTH_LEFT.

## Possible Strategies
1. Identify the two R cards in the queue.
2. Confirm they are in positions 1–3 (BOTH_LEFT).
3. Swap the R cards to positions 1 and 2 (front of the left half).

## Retrieved Lessons
- **key-color-position-based-rearrangement**: Rearranges R cards based on their initial positions.
- **state-prediction-q02-h03**: For K3 (R) with BOTH_LEFT, swap R cards to positions 1 and 2.

## Execution Checklist
1. **Locate R cards**: Identify positions of R81 (pos 1) and R72 (pos 3).
2. **Confirm position case**: Both in left half (positions 1–3).
3. **Apply rearrangement**: Swap R81 and R72 to positions 1 and 2.
4. **Verify queue**: Final queue becomes [R81, R72, G24, G91, B1, B97].

## Cautions
- Position cases override color priorities; unchanged queues still cost actions.
- Ensure the same key and case (K3 with R) always use the same rule.
- The action must be performed within the budget, even if the queue remains unchanged.