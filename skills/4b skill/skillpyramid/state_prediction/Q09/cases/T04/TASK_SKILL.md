# Color-Based Key Rearrangement for Q09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color R) with case BOTH_RIGHT on the given queue.

## Possible Strategies
1. Identify the two R cards in the queue.
2. Determine their positions (BOTH_RIGHT in this case).
3. Apply the rearrangement rule for K1 in BOTH_RIGHT case: swap the two R cards with the first two cards in the queue.

## Retrieved Lessons
- **K1 (R) in BOTH_RIGHT**: Swap the two R cards with the first two cards (as per state-prediction-q09-h15).
- **Color-based key press logic**: Use the framework to map color, position, and action interactions (color-based-key-rearrangement-framework).

## Execution Checklist
- **Current queue**: B97 G42 G51 B12 R91 R87
- **Key pressed**: K1 (color R)
- **Case**: BOTH_RIGHT
- **Action**: Swap R91 (position 5) and R87 (position 6) with B97 (position 1) and G42 (position 2)

## Cautions
- Assumes consistent case-specific rules for K1 in BOTH_RIGHT.
- Environment feedback may override predicted outcomes.
- Verify that the resulting queue maintains six distinct cards.

Current observations and environment feedback always override this skill.