# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with the inspected color R and case BOTH_RIGHT.

## Possible Strategies
1. Identify the two Red cards in the current queue.
2. Confirm they are in positions 4-6 (BOTH_RIGHT case).
3. Swap their order in the queue.

## Retrieved Lessons
- **state-prediction-q05-h14**: Pressing K2 reverses the order of the two Red cards regardless of their initial positions.
- **key-press-rearrangement-color-position**: BOTH_RIGHT case requires moving the two Red cards to the opposite half, but the action always reverses their order.

## Execution Checklist
- **Current queue**: B41 G64 B15 R5 R94 G75
- **Inspect color**: R (K2)
- **Case**: BOTH_RIGHT (both R cards in positions 4-6)
- **Action**: Swap the two Red cards (R5 at position 4 and R94 at position 5)

## Cautions
- Always verify the positions of the inspected color's cards before swapping.
- The rule applies only to the inspected color's cards.
- Current observations and environment feedback always override this skill.

The predicted queue after pressing K2 is: B41 G64 B15 R94 R5 G75.