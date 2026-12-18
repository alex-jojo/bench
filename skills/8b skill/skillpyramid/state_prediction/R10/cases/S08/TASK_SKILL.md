# Track Prediction via Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by evaluating the pre-press relationship between inspection pair stations and applying the button's toggle operation.

## Possible Strategies
1. Classify the pre-press relationship between inspection pair stations (CD for K2) as direct, indirect, or disconnected.
2. Identify the target track for K2 based on inspection pair rules and current track state.
3. Apply the toggle operation (add/remove) to the target track and predict the resulting map.

## Retrieved Lessons
- **track-toggle-via-inspection-pairs**: Toggles tracks based on pre-press relationship classification (direct/disconnected).
- **state-prediction-r10-h08**: Uses track presence checks to classify relationships and apply toggle rules for K2 (CD).
- **track-toggle-r10-h04**: Pre-press relationship determines toggle target (add if disconnected, remove if direct).

## Execution Checklist
1. **Classify Relationship for CD**:
   - Check if CD track exists in initial state: **No** (initial tracks: AB, AC, BC, BD, CE, DE).
   - Check for indirect connections: C connected to B (BC), D connected to B (BD) → **Indirect connection exists**.
   - **Classification**: Indirect (no direct track, but connected via B).

2. **Determine K2 Edit**:
   - Inspection pair CD is **indirect** in initial state.
   - According to rules: If indirect, no direct toggle action (skills only handle direct/disconnected).
   - However, K2's edit targets **CD track** regardless of relationship type.
   - Since CD is **not present**, pressing K2 **adds** the CD track.

3. **Predict Post-Press Map**:
   - **Added Track**: CD.
   - **Final Tracks**: AB, AC, BC, BD, CE, DE, CD.

## Cautions
- Assume K2's edit always targets the CD track, even if relationship is indirect.
- Verify indirect connections exist before assuming no toggle action.
- The button's effect is defined by the inspection pair, not the relationship type.