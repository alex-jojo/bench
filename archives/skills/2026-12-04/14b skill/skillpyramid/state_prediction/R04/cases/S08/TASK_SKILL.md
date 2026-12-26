# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by toggling the track between the assigned inspection pair (AB, CD, or BE) based on their pre-press relationship state.

## Possible Strategies
1. Identify the inspection pair from the button action (K2 → CD)
2. Evaluate the pre-press relationship between the pair (direct/indirect/disconnected)
3. Toggle the track between the pair: add if absent, remove if present
4. Maintain all other tracks unchanged

## Retrieved Lessons
- Core logic from `track-toggle-inspection-pair`: Toggle tracks based on inspection pair status
- From `state-prediction-r04-h07`: Relationship classification determines toggle behavior
- From `state-prediction-r04-h03`: Secondary modifications may apply under specific trajectory conditions

## Execution Checklist
1. **Identify inspection pair**: For K2, the pair is CD
2. **Check current track status**: 
   - Current tracks: AB, AC, BC, BD, CE, DE
   - CD is absent
3. **Classify relationship**:
   - C connected to B (BC), E (CE)
   - D connected to B (BD), E (DE)
   - C and D are indirectly connected via B or E
4. **Toggle track**: Add CD (since the pair is indirectly connected)
5. **Maintain other tracks**: All other tracks remain unchanged

## Cautions
- Same button may have different effects based on initial relationship state
- Must verify connectivity for indirect classification
- Assume toggle is addition when track is absent
- Secondary modifications (e.g., removing BD for K2) only apply under specific trajectory conditions not triggered here

Current observations and environment feedback always override this skill.