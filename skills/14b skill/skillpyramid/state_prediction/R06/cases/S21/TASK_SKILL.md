# Predict Track Modification After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 button, based on the pre-press relationship between stations A and B.

## Possible Strategies
1. Classify the pre-press relationship between A and B (direct/indirect/disconnected)
2. Apply K1's rule for that relationship:
   - If direct: Remove a track connected to A or B (e.g., AE)
   - If disconnected: Add AB track
   - If indirect: Add AB track (per H03/H13 patterns)
3. Update the track map with the modification

## Retrieved Lessons
- From state-prediction-r06-h13: When AB is direct (already connected), K1 removes a track connected to A or B (e.g., AE)
- From state-prediction-r06-h07: K1 removes AE when AB is direct (observed in step 6)
- From state-prediction-r06-h03: Direct relationship (AB present) triggers removal of connected track (e.g., AE)

## Execution Checklist
1. Verify current tracks: AB, AC, AD, AE, BD, BE, CE, DE
2. Check A-B relationship:
   - AB is present → direct relationship
3. Apply K1 rule for direct relationship:
   - Remove a track connected to A or B (AE is a valid target)
4. Update track map by removing AE

## Cautions
- Relationship classification depends on current track state
- Same action may have different effects in different states
- Track removal target may vary (AE in H07, BC in H19) but AE is most consistent for this state

Current observations and environment feedback always override this skill.