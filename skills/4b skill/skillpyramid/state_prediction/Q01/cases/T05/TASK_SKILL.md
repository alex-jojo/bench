# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with inspected color R in a SPLIT case, applying the canonical rearrangement rules for color-based moves.

## Possible Strategies
1. Identify the two red cards in the current queue.
2. Determine their positions relative to the SPLIT case (one in positions 1–3, one in 4–6).
3. Apply the move rule for K1 in SPLIT case: move the right red card to the front.
4. Return the modified queue state.

## Retrieved Lessons
- **key-color-rearrangement-rules**: Defines the action (move) for K1 in SPLIT case, moving the right red card to the front.

## Execution Checklist
- **Locate R cards**: Identify both red cards in the queue. Current queue: R87 (pos 1), R33 (pos 6).
- **Verify SPLIT case**: One red card in positions 1–3 (R87), one in 4–6 (R33).
- **Execute move**: Move the right red card (R33) to the front.
- **Validate queue**: Confirm the queue is updated to [R33, G59, B80, B85, G1, R87].

## Cautions
- Assumes the SPLIT case is correctly identified.
- If the queue remains unchanged after pressing, the action still counts as consumed.
- Follow the move rule strictly as defined in the key-color-rearrangement-rules skill.