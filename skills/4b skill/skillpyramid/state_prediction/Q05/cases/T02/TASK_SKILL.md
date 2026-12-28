# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with the case BOTH_RIGHT, focusing on reversing the order of the two red (R) cards.

## Possible Strategies
1. Identify the two red cards in the current queue.
2. Confirm they are in the RIGHT_HALF (positions 4–6).
3. Reverse their order while preserving other cards.

## Retrieved Lessons
- **state-prediction-q05-h14**: Pressing K2 reverses the order of the two red cards regardless of their initial positions.
- **key-press-rearrangement-color-position**: Apply position-based rules (BOTH_RIGHT) by swapping the two red cards.

## Execution Checklist
- **Current queue**: ["G9", "B76", "B12", "R19", "G87", "R38"]
- **Inspected color**: R (from inspection_colors: {"K2": "R"})
- **Case**: BOTH_RIGHT (both R cards in positions 4–6)
- **Action**: Swap the two red cards (R19 at 4 and R38 at 6) to reverse their order.

## Cautions
- Always verify the positions of the inspected color cards before applying the rule.
- Reversing order applies regardless of initial positions or other card placements.
- Current observations override any ambiguous rules.

Current observations and environment feedback always override this skill.