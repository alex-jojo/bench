# Track Map Prediction After K2 Press

This skill provides a structured approach to predict track connectivity states after pressing K2, using inspection_pairs and track toggling rules.

## Purpose
Determine the track relationship classification for station pair CD before pressing K2, then predict the resulting track map after the toggle operation.

## Possible Strategies
1. Verify current CD track state from initial observation
2. Apply K2 button's toggle effect based on inspection_pairs
3. Classify CD pair relationship in resulting map state

## Retrieved Lessons
- **state-prediction-r04-h11** confirms K2 (CD) classification depends on track presence
- **button-toggle-with-classifier** establishes toggle rules for inspection_pairs
- **track-relationship-classifier** defines direct/indirect/disconnected classifications

## Execution Checklist
1. **Confirm Current State**: CD track is present in initial observation
2. **Apply Toggle**: K2 removes CD track (since it's present)
3. **Classify Before Press**: CD pair is **direct** (track exists)
4. **Predict Post-Press**: CD track removed, resulting in **disconnected** state

## Cautions
- Ensure classification is based strictly on pre-press map state
- Verify toggle only affects specified track (CD)
- Note that indirect paths require alternative routes (e.g., A-D-E-B for A-B)

Current observations and environment feedback always override this skill.