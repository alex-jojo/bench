# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (B color) with SPLIT position case.

## Possible Strategies
1. Identify both B cards in the initial queue.
2. Verify if they are split (one in left half, one in right half).
3. Apply the SPLIT case rule: move the left B card to the right half and the right B card to the left half.

## Retrieved Lessons
- **SPLIT Case Rule**: When B cards are split, the left card is moved to the right half, and the right card is moved to the left half (state-prediction-q10-h14).
- **Color-Driven Rearrangement**: Key presses rearrange cards based on color and position case (state-prediction-q10-h16).

## Execution Checklist
1. **Locate B Cards**: Check initial queue for B cards.
   - Initial queue: R93 (1), B96 (2), G52 (3), G9 (4), B50 (5), R68 (6).
   - B cards at positions 2 (left) and 5 (right) → SPLIT case.

2. **Apply SPLIT Rule**:
   - Move left B (position 2) to right half (position 4).
   - Move right B (position 5) to left half (position 3).

3. **Resulting Queue**:
   - Position 1: R93
   - Position 2: G52
   - Position 3: B50
   - Position 4: B96
   - Position 5: G9
   - Position 6: R68

## Cautions
- Assumes consistent application of SPLIT rule for same key/case combinations.
- Validates SPLIT case before action.
- Current observations and environment feedback always override this skill.