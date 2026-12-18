# Predict K3 Split Color Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 with a split case for color B, applying established rearrangement rules for color-based card movement.

## Possible Strategies
1. Confirm inspection color B for K3
2. Verify SPLIT case (one B in left half, one in right half)
3. Apply shared split-case movement operation for K3
4. Generate next_state by reordering cards according to rearrangement rule

## Retrieved Lessons
- **move-right-card-to-left-half-in-split-cases**: For K3 (B), move the right card (in right half) to position 4 (right half) as demonstrated in state-prediction-q04-h20.
- **state-prediction-q04-h04**: Use delegated split-case logic for K3, moving the right card to position 4.
- **state-prediction-q04-h20**: Validate K3 split-case rule reuse, where the right card is relocated to position 4.

## Execution Checklist
- **Confirm inspection color**: Verify K3 corresponds to color B.
- **Check case type**: Ensure one B card is in left half (positions 1-3) and one in right half (positions 4-6).
- **Identify right card**: Locate the B card in the right half (position 6 in current queue).
- **Move right card**: Relocate the right B card (B52) to position 4, shifting existing cards right.
- **Generate next_state**: Construct new queue with updated positions.

## Cautions
- Assumes consistent rearrangement rules across split cases.
- Requires verified color positioning before applying transformations.
- If the queue remains unchanged, the action still costs one press.

Current observations and environment feedback always override this skill.