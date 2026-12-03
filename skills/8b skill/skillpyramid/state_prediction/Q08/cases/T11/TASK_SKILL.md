# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (color B) with a SPLIT position case, applying consistent rearrangement rules.

## Possible Strategies
1. Confirm B cards are in SPLIT positions (one in first three, one in last three).
2. Apply K3's SPLIT-case rule: move both B cards to the left half.
3. Output the resulting queue state after rearrangement.

## Retrieved Lessons
- **detect-position-case-and-move**: Use position-case detection to identify card locations and apply movement rules.
- **state-prediction-q08-h17**: For K3/B in SPLIT, move the rightmost B card to the left half.
- **state-prediction-q08-h18**: SPLIT case for K3/B requires both cards to be moved to the left half.

## Execution Checklist
1. **Verify SPLIT Case**: Confirm B cards are at positions 1 (B77) and 4 (B84).  
2. **Apply Movement**: Move B84 (position 4) to the left half (position 3), swapping with R54.  
3. **Output Result**: New queue is [B77, G43, B84, R54, G16, R78].

## Cautions
- Ensure movement rules are applied consistently for K3/SPLIT case.
- Verify card IDs remain unchanged; only positions are modified.
Current observations and environment feedback always override this skill.