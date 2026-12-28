# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the pre-press relationship of the inspection pair BE.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of BE (direct, indirect, or disconnected).
2. Apply the rule for K3 based on the relationship: if indirect, remove a track in the path; if disconnected, add BE.
3. Update the track map by applying the determined edit.

## Retrieved Lessons
- **K3 (BE) Rule**: When the relationship is indirect, the edit removes a track in the path (e.g., DE). When disconnected, the edit adds BE.
- **Relationship Classification**: BE is indirectly connected via A-D-E or B-D-A-E.
- **Track Path Analysis**: Current tracks include BD, DE, and AE, forming a path B-D-E and B-A-E.

## Execution Checklist
1. **Classify BE's relationship**: 
   - Check if BE has a direct track (none present).
   - Confirm indirect connection via A-D-E or B-D-A-E.
2. **Determine K3's edit**:
   - Since BE is indirectly connected, remove a track in the path (e.g., DE).
3. **Apply the edit**:
   - Remove DE from the track map.
4. **Verify the result**:
   - Confirm BE remains indirectly connected via A-D-E or B-D-A-E.

## Cautions
- Ensure the relationship classification matches the current track state.
- Verify that the edit action aligns with the relationship type (indirect vs. disconnected).
- Current observations and environment feedback always override this skill.