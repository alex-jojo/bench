# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing a button by analyzing the inspection pair relationship and applying toggle rules based on pre-press track presence.

## Possible Strategies
1. Identify the inspection pair for the target button (K2 → CD)
2. Check pre-press track presence for CD
3. Classify relationship as direct/indirect/disconnected
4. Apply toggle operation based on classification
5. Predict resulting track map

## Retrieved Lessons
- **track-toggle-via-inspection-pairs**: Toggles tracks based on pre-press relationship classification
- **state-prediction-r10-h08**: Uses track presence checks to determine button press effects
- **track-toggle-r10-h04**: Applies toggle rules based on inspection pair relationships

## Execution Checklist
1. **Verify Initial Tracks**: Confirm current tracks are AB, AC, AD, AE, BC, BD, CE, DE
2. **Identify Inspection Pair**: K2 corresponds to CD
3. **Check Track Presence**: CD is not in initial tracks
4. **Classify Relationship**: 
   - CD has no direct track
   - C connected to A (AC), D connected to A (AD) → indirect route exists
   - Classification: **indirect**
5. **Apply Toggle Rule**: 
   - For K2 (CD), if disconnected → add CD
   - If direct → remove CD
   - Since CD is not present (disconnected) but has indirect route, apply **add CD**
6. **Predict Post-Press Tracks**: Add CD to initial tracks

## Cautions
- Assumes consistent button behavior across states
- Requires accurate initial track state observation
- Indirect relationships may affect classification but follow toggle rules based on track presence

Current observations and environment feedback always override this skill.