# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) by identifying the pre-press relationship of the inspection pair and applying the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of CD (direct/indirect/disconnected).
2. Apply the rule table for K2 based on the relationship (remove CD if direct, add CD if disconnected).
3. Generate the final track map after the edit.

## Retrieved Lessons
- **K2 (CD)**: When the pair is **direct** (track exists), the edit is to **remove** the track (state-prediction-r04-h10, state-prediction-r04-h13).
- **CD Relationship**: In the initial state, CD is present (direct), so the edit is to remove it (state-prediction-r04-h13).
- **Track Map Consistency**: Ensure the edit aligns with the rule table and the current track configuration (state-prediction-r04-h06).

## Execution Checklist
1. **Identify Pre-Press Relationship**: Check if CD is present (direct) or absent (disconnected).
2. **Apply Edit**: 
   - If direct (CD present), remove CD.
   - If disconnected (CD absent), add CD.
3. **Generate Final Track Map**: Remove or add CD as per the edit and list all tracks.

## Cautions
- Ensure the pre-press relationship is correctly classified before applying the edit.
- Verify that the action aligns with the rule table for K2.
- Current observations and environment feedback always override this skill.