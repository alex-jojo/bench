# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a key press to rearrange the two cards of the inspected color (G) based on their positions and color-specific rules when the position case is BOTH_LEFT.

## Possible Strategies
1. Identify the two cards of the inspected color (G) in the current queue.
2. Determine their positions to confirm the case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
3. Apply the rearrangement rule for K3 (G) and BOTH_LEFT case.
4. Generate the updated queue state.

## Retrieved Lessons
- **state-prediction-q07-h15**: Color-position rearrangement logic for key presses.
- **key-press-color-position-adjustment**: Specific rules for G color and BOTH_LEFT case (swap positions 1 and 2).
- **state-prediction-q07-h11**: Consistent utility for color-based queue adjustments.

## Execution Checklist
1. **Identify G cards**: Check the current queue for two cards with color G.
   - Current queue: G30 (pos 1), R31 (pos 2), G5 (pos 3), B44 (pos 4), B64 (pos 5), R59 (pos 6).
   - G cards are at positions 1 and 3 → BOTH_LEFT case.

2. **Apply K3 (G) rearrangement rule for BOTH_LEFT**:
   - Swap the two G cards to positions 1 and 2 (as per key-press-color-position-adjustment rules).

3. **Generate new queue**:
   - After swap: G5 (pos 1), R31 (pos 2), G30 (pos 3), B44 (pos 4), B64 (pos 5), R59 (pos 6).

## Cautions
- Assumes the same key and case use fixed rearrangement rules (e.g., K3 and BOTH_LEFT always swap positions 1 and 2).
- No explicit rules are provided for this specific case, so predictions are based on inferred patterns from similar skills.
- Always verify the position case and color assignment before applying rearrangement rules.

Current observations and environment feedback always override this skill.