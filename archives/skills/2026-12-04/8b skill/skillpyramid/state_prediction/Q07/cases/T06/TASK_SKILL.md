# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Red) with a BOTH_LEFT position case, applying color-specific rearrangement rules.

## Possible Strategies
1. **Classify Position Case**: Confirm both R cards are in the left half (positions 1–3).
2. **Apply K2 Rule**: Move one R card to the right half (positions 4–6) based on observed patterns.
3. **Compute Final State**: Adjust the queue to reflect the rearrangement.

## Retrieved Lessons
- **Color-Position Case Handling**: Use `color-position-case-handling` to validate BOTH_LEFT for R (positions 1 and 2).
- **K2 Rearrangement**: From `state-prediction-q07-h16`, pressing K2 with BOTH_LEFT R cards moves one R to the right half (e.g., position 2 → 5).

## Execution Checklist
- **Verify Position Case**: Confirm R cards are at positions 1 (R43) and 2 (R85).
- **Apply Transformation**: Move R85 (position 2) to position 5.
- **Output Result**: Queue becomes [B70, R43, G69, B10, R85, G31].

## Cautions
- Assumes consistent movement of the left R card to the right half.
- No explicit rule for exact target position, relies on observed examples.
Current observations and environment feedback always override this skill.