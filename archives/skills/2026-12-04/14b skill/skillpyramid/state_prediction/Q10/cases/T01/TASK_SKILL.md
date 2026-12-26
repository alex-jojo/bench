# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for queue rearrangement after pressing a key (K1, K2, or K3) based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color's cards.

## Possible Strategies
Apply the key-specific rearrangement rule based on the spatial configuration of the inspected color's cards. For K2 (B) with BOTH_LEFT configuration, shift the two blue cards left by one position and move the card at position 1 to the end.

## Retrieved Lessons
- **key-color-configuration-rearrangement**: Provides pattern for key press actions based on color configurations.
- **state-prediction-q10-h05**: Contains provisional logic for K2 presses with BOTH_LEFT positioning.
- **state-prediction-q10-h04**: Includes terms related to color-based queue prediction after key presses.

## Execution Checklist
1. Identify the inspection color for K2 (B) based on the `inspection_colors` map.
2. Locate both blue cards in the current queue: B44 (position 1) and B12 (position 2).
3. Verify the spatial configuration is BOTH_LEFT (both cards in positions 1-3).
4. Apply the K2-specific rearrangement rule for BOTH_LEFT:
   - Shift the two blue cards left by one position (positions 1 and 2 remain unchanged).
   - Move the card at position 1 (B44) to the end of the queue (position 6).
5. Predict the resulting queue: [B12, R43, G18, G34, R94, B44].

## Cautions
- Position case may change dynamically after the press.
- Some keys may have non-deterministic effects not fully captured by the retrieved rules.
- Initial observation may contain misleading card IDs that do not affect behavior.

Current observations and environment feedback always override this skill.