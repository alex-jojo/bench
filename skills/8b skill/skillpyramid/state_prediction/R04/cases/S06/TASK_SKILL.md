# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the track corresponding to a button's inspection pair (AB/CD/BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

## Possible Strategies
1. **Check Track Presence:** Verify if the inspection pair's track (CD for K2) exists in the current map.
2. **Classify Pre-Press Relationship:** 
   - If CD track exists → direct
   - If absent, check connectivity via other tracks (AC, AE, CE, DE, BD, AB)
3. **Apply Toggle Operation:** Add CD track if absent or remove it if present.
4. **Predict Post-Press State:** Update track map and reclassify relationship based on new state.

## Retrieved Lessons
- **button-toggle-track-relationship-classifier** ensures track toggles only affect the inspection pair's track.
- Pre-press classification depends on current track state and connectivity, not post-press changes.

## Execution Checklist
- **Input:** Current tracks [AB, AC, AE, BD, CE, DE], action K2 (CD pair)
- **Step 1:** Confirm CD track is absent from current tracks
- **Step 2:** Check connectivity between C and D:
  - C connected to A (AC), E (CE)
  - D connected to B (BD), E (DE)
  - Path: C → A → E → D (indirect connection)
- **Step 3:** Toggle CD track (add it)
- **Step 4:** Post-press tracks: [AB, AC, AE, BD, CE, DE, CD]
- **Step 5:** Post-press relationship: direct (CD track exists)

## Cautions
- **No disconnected cases** observed in current state due to existing paths
- Always verify track presence before toggling
- Connectivity checks must consider all existing tracks
Current observations and environment feedback always override this skill.