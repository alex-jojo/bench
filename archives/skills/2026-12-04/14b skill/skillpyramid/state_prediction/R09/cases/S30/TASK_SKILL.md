# Track Toggle and Classification Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction with connectivity classification after a button press affecting a specific station pair

## Possible Strategies
1. Identify the inspection pair from the action (K1=AB, K2=CD, K3=BE)
2. Check if the inspection pair has a direct track in the current state
3. Toggle the track presence (remove if direct, add if indirect/disconnected)
4. Update the full track map
5. Classify the pair relationship in the post-press state

## Retrieved Lessons
- **button-press-track-toggle-based-on-relationship**: Pressing a button toggles the inspection pair's track based on pre-press connectivity status. If direct, remove the track; if indirect/disconnected, add a track.
- **state-prediction-r09-h10**: Confirmed that direct pairs have their track removed, and disconnected pairs have their track added. Some edge cases show alternative behavior but the core rule holds.

## Execution Checklist
1. **Identify inspection pair**: For action K3, the pair is BE
2. **Check current state**: Current tracks include BE (direct connection)
3. **Toggle track**: Remove BE from the track list
4. **Update track map**: Final tracks = [AB, AE, BC, BD, CD, CE, DE]
5. **Classify post-press relationship**:
   - Check connectivity between B and E without BE track
   - B is connected to D (BD), D is connected to E (DE) → indirect path exists
   - Classification: indirect

## Cautions
- Same button may have different effects depending on initial connectivity state
- Verify pre-press track status before toggling
- Some edge cases show non-inspection-pair track modifications (e.g., BD added instead of CD), but these are untested and not part of the core rule

Current observations and environment feedback always override this skill.