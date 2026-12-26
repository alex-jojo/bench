# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the current state of tracks and the consistent effect of button presses on track modifications.

## Possible Strategies
1. **Identify K2's Effect**: Determine whether pressing K2 adds or removes the track between C and D based on the current state.
2. **Apply the Effect**: Modify the track map accordingly.
3. **Verify the Result**: Ensure the resulting track configuration matches the expected outcome.

## Retrieved Lessons
- **Toggle Rule**: Pressing a button (K1/K2/K3) toggles the presence of the track between the two stations in the inspection pair. If the track is absent, it is added; if present, it is removed.
- **State Dependency**: The effect of a button press depends on the current state of the track. For K2 (CD), the track is absent in the current state, so pressing K2 adds it.
- **Consistent Edit**: The same button and relationship always select the same edit, ensuring predictable outcomes.

## Execution Checklist
- **Current Tracks**: AB, AC, BC, BD, CE, DE (CD is absent).
- **Press K2 (CD)**: Add the track between C and D since it is not present.
- **Resulting Tracks**: AB, AC, BC, BD, CE, DE, CD.

## Cautions
- **Button Effects**: While the toggle rule is consistent, some steps may show inconsistencies (e.g., removal of BC when CD is pressed). However, the same button and relationship always select the same edit.
- **State Dependency**: The outcome depends on the current state of the track. If CD were present, pressing K2 would remove it.
- **Verification**: Always verify the resulting track configuration to ensure it matches the expected outcome.

Current observations and environment feedback always override this skill.