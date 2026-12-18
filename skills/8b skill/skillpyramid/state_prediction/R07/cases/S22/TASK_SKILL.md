# Track State Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and classify the relationship between inspection pair stations after a button press, ensuring deterministic track toggles.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K3 → BE).
2. Confirm pre-press track existence (BE is present in current tracks).
3. Apply toggle operation to remove BE track.
4. Classify new relationship between B and E based on updated map state.

## Retrieved Lessons
- **toggle-inspection-pair-track**: Ensures deterministic track modification for inspection pairs.
- **state-prediction-r07-h01**: Validates pre-press relationship by checking track presence before toggle.
- **state-prediction-r07-h14**: Classifies post-toggle relationships by analyzing connectivity via indirect routes.

## Execution Checklist
- **Input**: Inspection pair BE (K3), current tracks [AB, AE, BC, BD, BE, CE, DE].
- **Step 1**: Confirm BE track exists in current state (it does).
- **Step 2**: Apply toggle to remove BE track (new tracks: AB, AE, BC, BD, CE, DE).
- **Step 3**: Check connectivity between B and E post-removal:
  - B connected to D (BD), D connected to E (DE) → indirect route exists.
- **Output**: Pre-press relationship is **direct** (BE track present), post-press relationship is **indirect**.

## Cautions
- Assumes consistent toggle behavior; verify track presence/absence before/after operations.
- Ensure no unintended modifications to non-inspection pair tracks.
- Validate indirect routes via existing connections (e.g., BD + DE for B-E connectivity).