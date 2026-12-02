# Track Toggle Classification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map and relationship classification after a button press using inspection pairs and initial track data.

## Possible Strategies
1. Analyze the initial track configuration to determine the current state of the inspection pair
2. Classify the relationship (direct/indirect/disconnected) based on track connectivity
3. Apply the button press to toggle the specified track
4. Predict the resulting track map and updated classification

## Retrieved Lessons
- **K1 (AB)** toggles the AB track (verified in trajectory H04)
- **Classification rules**: 
  - Direct: Track exists between stations
  - Indirect: Path exists through other stations
  - Disconnected: No path exists
- **Initial state analysis**: 
  - Stations A and B are connected via C (AC-BC) 
  - AB track is absent in initial configuration

## Execution Checklist
1. **Verify initial track state**: Confirm AB is not present in [AC, AD, BC, BD, CD, CE, DE]
2. **Classify relationship**: 
   - A connected to C (AC)
   - B connected to C (BC)
   - Path exists through C → Indirect connection
3. **Apply button press**: 
   - K1 toggles AB track (add since it's absent)
4. **Predict new track map**: 
   - New tracks: AC, AD, BC, BD, CD, CE, DE, AB
5. **Validate classification**: 
   - With AB added, direct connection exists
   - But question asks for classification **before** press → remains indirect

## Cautions
- Button effects depend on initial state (AB absent)
- Track additions/removals affect connectivity classifications
- Multiple routes may alter direct/indirect classifications
- Always verify track existence before classification

Current observations and environment feedback always override this skill.