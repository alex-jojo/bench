# Key Press Rearrangement for K3 (Green) in SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) with a SPLIT case, which involves swapping the two Green cards regardless of their initial positions.

## Possible Strategies
1. Identify the two Green cards in the current queue.
2. Confirm they are in split positions (one in first half, one in second).
3. Swap their order in the queue.

## Retrieved Lessons
- **state-prediction-q05-h14**: Pressing K3 always reverses the order of the two Green cards, regardless of their initial positions or the case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **key-press-rearrangement-color-position**: SPLIT case requires swapping the two cards, and the case determines position grouping but does not affect the swap action.

## Execution Checklist
- **Locate Green cards**: Identify both Green cards in the current queue.
- **Confirm SPLIT case**: Verify one Green card is in positions 1–3, the other in 4–6.
- **Swap positions**: Exchange the order of the two Green cards while preserving other cards.

## Cautions
- The case (BOTH_LEFT, BOTH_RIGHT, SPLIT) determines position grouping but does not alter the swap action.
- Always swap the two inspected cards regardless of their initial positions.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.