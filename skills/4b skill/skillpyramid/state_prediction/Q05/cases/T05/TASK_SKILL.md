# Key Press Rearrangement for K3 (Color G) with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with BOTH_LEFT case by swapping the two G cards in the left half.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm they are in the left half (positions 1-3) as per the case.
3. Swap their positions to reverse their order.
4. Preserve the rest of the queue unchanged.

## Retrieved Lessons
- **state-prediction-q05-h14**: Key press action for K3 reverses the order of the two G cards regardless of their initial positions.
- **key-press-rearrangement-color-position**: Case (BOTH_LEFT) determines initial positions but action always swaps the two cards' order.

## Execution Checklist
- **Identify G cards**: Check positions 1-3 for both G cards.
- **Confirm BOTH_LEFT**: Both G cards must be in positions 1-3.
- **Swap G cards**: Reverse their order in the queue.
- **Preserve other cards**: Leave non-G cards in their original positions.

## Cautions
- The case determines initial positions but does not affect the action's effect (always swap).
- Action counts as a press even if the queue remains unchanged.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.