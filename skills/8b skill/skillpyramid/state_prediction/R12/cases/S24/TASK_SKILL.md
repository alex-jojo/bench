# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by classifying the pre-press relationship of its inspection pair and applying the corresponding edit.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K3 → BE).
2. Classify the pre-press relationship of BE (direct/indirect/disconnected) based on current tracks.
3. Apply the toggle operation to the BE track according to the relationship classification.
4. Predict the resulting track map after the edit.

## Retrieved Lessons
- **K3 (BE) Edit Rules (state-prediction-r12-h09):** 
  - Direct relationship → Remove BE.
  - Indirect relationship → Remove a track connected to E (e.g., CE).
  - Disconnected relationship → Add a track connected to B (e.g., BD).
- **Button Action Logic (state-prediction-r12-h02):** 
  - Pressing K3 toggles the BE track. If BE exists, it is removed; if absent, it is added.
- **Track Connectivity (state-prediction-r12-h07):** 
  - K3 adds tracks connected to B when disconnected, removes tracks connected to E when indirect.

## Execution Checklist
1. **Confirm Inspection Pair:** K3 corresponds to BE.
2. **Classify Pre-Press Relationship:** 
   - Check if BE exists in current tracks. 
   - Current tracks include BE → **Direct relationship**.
3. **Apply Edit:** 
   - Direct relationship → Remove BE.
4. **Predict Post-Press Tracks:** 
   - Remove BE from current tracks: 
     `AB, AC, AE, BC, BD, CD, CE, DE`.

## Cautions
- The same button may have different effects based on the current track configuration. Always verify the pre-press relationship classification.
- If BE is removed, ensure no other tracks are altered unless explicitly specified by the button's rule.
- Current observations and environment feedback always override this skill.