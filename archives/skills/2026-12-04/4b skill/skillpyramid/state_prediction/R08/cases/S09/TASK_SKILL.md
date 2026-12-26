# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on initial state and button behavior rules.

## Possible Strategies
1. Classify the pair BE before the press as indirect (connected via D and C).
2. Apply the button press to toggle the BE track (add if absent, remove if present).
3. Verify the updated track map after the press.

## Retrieved Lessons
- **Button Action Consistency**: Pressing K3 removes the track between BE. If the track is absent, it is added (toggle behavior).
- **State Dependency**: The effect of the button press depends on the current track state. If BE is not present, pressing K3 adds it.

## Execution Checklist
1. **Classify BE before press**: 
   - Check existing tracks: AB, AD, BC, BD, CE, DE.
   - B is connected to D and C; E is connected to D and C. BE is indirectly connected via D/C. **Classification: indirect**.
2. **Apply K3 button press**:
   - BE is not present in the initial state. Pressing K3 adds BE.
3. **Verify updated track map**:
   - After pressing K3, BE is added. Final tracks: AB, AD, BC, BD, CE, DE, BE.

## Cautions
- Button effects may vary based on track presence. Ensure the toggle behavior is applied correctly.
- Conflicts between skills (e.g., K3 removing BE vs. adding BE) suggest the button's effect depends on the map's state. Always verify consistency with the current track list.
Current observations and environment feedback always override this skill.