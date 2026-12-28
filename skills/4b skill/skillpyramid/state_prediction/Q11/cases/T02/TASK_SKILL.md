# Key-Driven Queue Rearrangement System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with case BOTH_RIGHT, applying color-specific rearrangement rules based on card positions.

## Possible Strategies
1. Identify the two Green cards in the current queue.
2. Determine the positional case (BOTH_RIGHT) and apply the corresponding rule.
3. Rearrange the queue according to the rule for K2 in BOTH_RIGHT.

## Retrieved Lessons
- **K2 (Green) in BOTH_RIGHT**: When both Green cards are in positions 4–6, they are moved to the left half by swapping with the left half cards (positions 3 and 4 in the example trajectory H20).
- **Queue transformation logic**: Swap the Green cards with the cards in positions 3 and 4 when in BOTH_RIGHT.

## Execution Checklist
- **Identify Green cards**: Current queue has G36 (position 5) and G54 (position 6).
- **Apply BOTH_RIGHT rule**: Swap G36 and G54 with positions 3 (B29) and 4 (R78).
- **Rearrange queue**: New positions are G36 (3), G54 (4), B29 (5), R78 (6).

## Cautions
- Assumes consistent rule application for K2 in BOTH_RIGHT as per trajectory H20.
- Environmental feedback may override predicted outcomes.

Current observations and environment feedback always override this skill.