# Predict Queue After K3 Press (R, BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-queue rearrangement for K3 (R) when both R cards are in positions 4–6 (BOTH_RIGHT)

## Possible Strategies
Apply the configuration-specific rearrangement rule for K3 when R cards are in the right half of the queue, based on observed patterns in state-prediction-q10-h05 and related skills.

## Retrieved Lessons
- **state-prediction-q10-h05** confirms that when both cards of the inspected color are in the same half (BOTH_RIGHT), pressing the key shifts them left by one position and moves the card immediately before them to the end of the queue.
- **key-color-configuration-rearrangement** provides the general framework that the same key and configuration will consistently apply the same rearrangement rule.

## Execution Checklist
1. **Identify R cards**: Locate both red cards in the current queue (R63 at position 4, R84 at position 5).
2. **Confirm position case**: Verify both R cards are in positions 4–6 (BOTH_RIGHT).
3. **Apply rearrangement rule**:
   - Shift R cards left by one position (positions 4–5 → 3–4).
   - Move the card immediately before the first R card (position 3: B27) to the end of the queue (position 6).
4. **Compute new queue**:
   - Before: [G78, B60, B27, R63, R84, G1]
   - After: [G78, B60, R63, R84, G1, B27]

## Cautions
- This rule applies only to the BOTH_RIGHT configuration for K3. Split or BOTH_LEFT cases may follow different patterns not tested in this trajectory.
- The observed rule (from h05) may not align with all provisional skills (e.g., h06). Use current observation and environment feedback to validate.

Current observations and environment feedback always override this skill.