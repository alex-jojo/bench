# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the inspection pair BE and its pre-press relationship.

## Possible Strategies
1. **Determine Pre-Press Relationship**: Classify BE as direct, indirect, or disconnected before the press. Since no tracks exist initially, BE is disconnected.
2. **Apply K3 Rule**: Based on the consistent rule for K3, add BE when it is absent.
3. **Validate Action**: Ensure the action aligns with the rule that the same button and relationship always select the same edit.

## Retrieved Lessons
- **K3 Rule**: When BE is disconnected (absent), pressing K3 adds the track BE. (state-prediction-r11-h08)
- **Pre-Press Relationship**: BE is disconnected in the initial state (no direct track, no indirect connection). (state-prediction-r11-h01)

## Execution Checklist
- **Step 1**: Confirm BE is disconnected (no direct track, no indirect path). 
- **Step 2**: Press K3 to add BE, as it is absent and the relationship is disconnected.
- **Step 3**: Verify the after-state includes BE as the added track.

## Cautions
- **Contradictory Trajectories**: Some trajectories show K3 removing tracks connected to E (e.g., CE), but this may depend on the current state. In the initial state (no tracks), the rule is to add BE.
- **Consistency Check**: Ensure the action aligns with the rule that the same button and relationship always select the same edit. If BE is disconnected, the edit is to add BE.

Current observations and environment feedback always override this skill.