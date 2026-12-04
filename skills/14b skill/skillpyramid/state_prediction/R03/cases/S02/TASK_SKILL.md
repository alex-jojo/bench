# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by analyzing the pre-press relationship between the inspection pair and applying state-dependent toggle logic.

## Possible Strategies
1. Identify the inspection pair assigned to the pressed button (K2 → CD)
2. Determine the pre-press relationship between the pair's stations (direct/indirect/disconnected)
3. Apply toggle operation based on relationship:
   - Direct: Remove the direct track (CD)
   - Indirect: Toggle a connected track (e.g., BD, CE)
   - Disconnected: Add the direct track (CD)
4. Generate the new track configuration by modifying only the relevant track

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggle a track connected to the inspection pair based on the pre-press relationship. For K2 (CD), if the relationship is direct, remove CD.
- **state-prediction-r03-h03**: K2 adds CD when C-D are disconnected, removes CD when connected (direct).

## Execution Checklist
1. Confirm the inspection pair for K2 is CD
2. Check current tracks for CD presence (present in initial observation)
3. Classify relationship between C and D as **direct** (CD exists)
4. Apply toggle: Remove CD from the track list
5. Maintain all other tracks unchanged

## Cautions
- Same button may have different effects in different states; must verify relationship classification before applying toggle
- Do not assume other tracks are modified - only the inspection pair's relevant track is toggled
- Ensure the toggle aligns with the pre-press relationship classification

Current observations and environment feedback always override this skill.