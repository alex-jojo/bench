# Color-Position Branching Key Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (B) with case BOTH_RIGHT based on color-specific positional branching rules.

## Possible Strategies
1. Map K2 to color B.
2. Identify both B cards in the current queue: B1 (pos 4) and B57 (pos 5).
3. Confirm both are in positions 4–6 (BOTH_RIGHT case).
4. Apply the rule for K2 in BOTH_RIGHT: no change to the queue.
5. Generate next_state as the same as the current queue.

## Retrieved Lessons
- **color-position-branching-key-rearrangement**: Maps keys to colors and applies case-based rules.
- **state-prediction-q10-h05**: Specifies that K2 in BOTH_RIGHT leaves the queue unchanged.
- **state-prediction-q10-h18**: Confirms B cards in right half are moved to front, but this conflicts with h05. However, h05 is explicitly stated for K2 in BOTH_RIGHT, so it takes precedence.

## Execution Checklist
- **Identify key and color**: K2 → B.
- **Locate B cards**: B1 (pos 4), B57 (pos 5).
- **Confirm case**: BOTH_RIGHT (positions 4–6).
- **Apply rule**: No change to queue.
- **Generate next_state**: Same as current queue: [R98, R90, G16, B1, B57, G99].

## Cautions
- Assumes consistent rule application across states.
- If environment-specific rules differ, adjust based on feedback.
- Conflicts between h05 and h18 are resolved by prioritizing h05 for K2 in BOTH_RIGHT.