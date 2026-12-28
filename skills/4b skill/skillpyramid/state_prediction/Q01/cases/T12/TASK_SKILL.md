# Key-Color Rearrangement Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define consistent rules for key presses based on the inspected color and the positions of the two cards of that color, ensuring predictable and reusable behavior across trajectories.

## Possible Strategies
1. Identify the inspected color (R for K1) and locate both cards of that color in the queue.
2. Determine the branch (BOTH_RIGHT) based on card positions.
3. Apply the action (swap) as per the rules for the key and branch.

## Retrieved Lessons
- **Key-color mapping**: K1 corresponds to red (R), K2 to blue (B), K3 to green (G).
- **Branch determination**: BOTH_RIGHT means both cards are in positions 4–6.
- **Action logic**: For K1 with BOTH_RIGHT, swap the two red cards.

## Execution Checklist
- Confirm the inspected color is R (from K1).
- Identify both R cards in the queue: R74 (position 4) and R57 (position 5).
- Verify the case is BOTH_RIGHT (both in right half).
- Swap the two red cards (R74 ↔ R57).

## Cautions
- Action costs budget even if queue remains unchanged.
- Position analysis must be accurate to apply correct rule.
- Rules apply to all valid configurations, including edge cases.

Current observations and environment feedback always override this skill.