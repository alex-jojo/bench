# Track Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (inspection pair CD) based on the pre-press relationship between C and D.

## Possible Strategies
1. Analyze current tracks for CD connection status
2. Classify CD relationship (direct/indirect/disconnected)
3. Determine K2's edit operation for that relationship
4. Apply the edit to the track map

## Retrieved Lessons
- From state-prediction-r06-h13: When CD is indirectly connected, K2 removes a track connected to C or D (e.g., AC)
- From state-prediction-r06-h03: Observed removal of AC when C-D were indirectly connected via A
- From state-prediction-r06-h19: K2 removes tracks connected to C/D when they are indirectly connected

## Execution Checklist
1. Check current tracks: AB, AC, AD, BC, BD, CE, DE
2. Determine C-D relationship:
   - No direct CD track
   - Multiple indirect paths (C-A-D, C-B-D, C-E-D)
   - Relationship is *indirect*
3. Apply K2 rule for indirect CD:
   - Remove a track connected to C or D
   - Most consistent historical action: remove AC
4. Resulting tracks after removal: AB, AD, BC, BD, CE, DE

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Edit rules may vary by relationship type
- Must ensure edits only affect the target track

Current observations and environment feedback always override this skill.