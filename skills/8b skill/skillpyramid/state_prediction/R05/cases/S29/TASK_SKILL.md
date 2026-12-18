# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the relationship between its inspection pair before the press.

## Possible Strategies
1. Identify the inspection pair for the button (e.g., K1 → AB).
2. Determine the current relationship (direct/indirect/disconnected) between the pair based on existing tracks.
3. Apply the button's toggle effect as defined by the inspection pair and relationship.
4. Update the track map and classify the new relationship.

## Retrieved Lessons
- **K1 (AB)**: Toggles the direct track between A and B. If absent, adds it; if present, removes it (state-prediction-r05-h19).
- **Relationship Classification**: Direct if a track exists; indirect if connected via other stations; disconnected if no route exists (state-prediction-r05-h05).
- **Pre-Press Analysis**: For K1, the relationship is indirect in the initial state (state-prediction-r05-h19).

## Execution Checklist
- **Step 1**: Confirm inspection pair (K1 → AB).
- **Step 2**: Check current tracks: AC, AD, BC, BD, DE.
- **Step 3**: Determine relationship between A and B: Indirect (connected via C/D).
- **Step 4**: Apply K1's effect: Toggle AB track (add since it's absent).
- **Step 5**: Update tracks: AC, AD, BC, BD, DE, AB.
- **Step 6**: Classify new relationship: Direct (AB track exists).

## Cautions
- Assumes consistent button behavior; verify initial track state accuracy.
- If the relationship classification conflicts with observed edits, re-evaluate the toggle mechanism.
- Avoid assuming edits beyond the inspection pair unless explicitly stated.