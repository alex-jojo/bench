# Predict K1 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 with a split color case for red cards (R) based on position-specific transformation rules.

## Possible Strategies
1. Confirm K1's assigned color (R) from inspection_colors
2. Locate both R cards in the current queue
3. Apply split case transformation rule for K1
4. Generate next_state queue order based on fixed transformation patterns

## Retrieved Lessons
- **K1 (R) SPLIT case**: Move the leftmost R card to position 1 (as observed in trajectory H03)
- **Consistent pattern**: When R cards are split (one in left half, one in right half), the left R card is moved to the first position while preserving the right R card's position
- **Verification**: Ensure the transformation maintains the same key-color association and position case logic

## Execution Checklist
1. **Confirm color association**: K1 is associated with red (R) cards
2. **Identify R positions**: Current queue has R15 (position 3) and R29 (position 6) - SPLIT case
3. **Apply transformation**: Move leftmost R (R15 at position 3) to position 1
4. **Generate next_state**: 
   - Position 1: R15 (from original position 3)
   - Positions 2-6: G25, G47, B46, B5, R29 (unchanged except for R15 movement)

## Cautions
- Assumes the rule from trajectory H03 applies here despite conflicting rules in other trajectories
- Requires accurate initial position detection
- Actions that leave the queue unchanged still cost one action

Current observations and environment feedback always override this skill.