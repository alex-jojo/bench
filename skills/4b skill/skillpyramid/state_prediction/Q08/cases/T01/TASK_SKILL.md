# Key Press Queue Rearrangement with B Color and BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level framework for systematically applying color-based transformations to achieve target queue configurations via iterative key presses, leveraging positional states (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each color (G, R, B).

## Possible Strategies
1. **Identify the color and key**: K3 corresponds to color B.
2. **Check the positional state**: Both B cards are in positions 1 and 3 (BOTH_LEFT).
3. **Apply the rearrangement rule**: For K3/B/BOTH_LEFT, the rule is to move both B cards to the left half (positions 1–3). Since they are already in the left half, no change is required.
4. **Execute the action**: The queue remains unchanged after pressing K3.
5. **Repeat**: Confirm the queue matches the target configuration or proceed with next steps.

## Retrieved Lessons
- **key-press-queue-rearrangement-color-position**: Color-position-based rules for K1/G, K2/R, and K3/B.
- **state-prediction-q08-h17**: Key-specific rearrangement rules for K3/B, including SPLIT case swaps.
- **state-prediction-q08-h15**: Case-dependent positioning rules for K3/B, where BOTH_LEFT cases leave the queue unchanged.

## Execution Checklist
- **Locate B cards**: B25 (position 1), B61 (position 3).
- **Confirm BOTH_LEFT case**: Both B cards in positions 1–3.
- **Apply K3/B/BOTH_LEFT rule**: No change to the queue.
- **Validate next_state**: Queue remains [B25, R2, B61, G98, G14, R30].

## Cautions
- Rule application depends on unprovided rule table; current observation overrides skill logic.
- If the target queue is already achieved, the attempt ends with reward 1.
- Ensure the same key and case use consistent rearrangement rules across all instances.