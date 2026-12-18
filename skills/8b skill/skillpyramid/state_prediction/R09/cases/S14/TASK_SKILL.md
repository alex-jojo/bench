# Track Map Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the pre-press relationship of the inspection pair BE.

## Possible Strategies
1. Identify the inspection pair for K3 (BE)
2. Determine the pre-press relationship of BE (direct/indirect/disconnected)
3. Apply the button's toggle effect based on the relationship
4. Predict the resulting track map

## Retrieved Lessons
- **K3 (BE) Rule**: Pressing K3 toggles the BE track. If BE is present (direct), it is removed; if absent (disconnected), it is added. Indirect connections trigger secondary effects (e.g., removing AD) but this is context-dependent.
- **Current Track State**: BE is explicitly listed in the initial tracks, confirming a direct connection.
- **Relationship Classification**: Direct connections have an existing track, indirect connections require routing through other stations, and disconnected pairs have no route.

## Execution Checklist
1. **Verify Inspection Pair**: K3's inspection pair is BE (from inspection_pairs: {"K1": "AB", "K2": "CD", "K3": "BE"}).
2. **Check Pre-Press State**: Current tracks include BE (from initial_observation: ["AB", "AC", "AE", "BC", "BD", "BE", "CD"]).
3. **Classify Relationship**: BE has a direct track (present), so the pre-press relationship is **direct**.
4. **Apply Toggle Effect**: Pressing K3 removes the BE track (per rule: direct → remove).
5. **Predict New Map**: Remove BE from the track list, keeping all other tracks intact.

## Cautions
- The rule assumes consistent behavior across states, but secondary effects (e.g., removing AD) may occur in different contexts.
- Always verify the current track state before applying the toggle.
- The inspection pair's relationship classification is critical for determining the exact effect.

Current observations and environment feedback always override this skill.