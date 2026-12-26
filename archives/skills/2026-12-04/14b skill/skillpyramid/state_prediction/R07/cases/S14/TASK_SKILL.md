# Track Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict track configuration after pressing K3 (BE pair) based on relationship state (direct/indirect/disconnected)

## Possible Strategies
1. Classify BE relationship state before K3 press
2. Apply toggle effect based on relationship state:
   - Direct: Remove BE track (per h19, h11)
   - Indirect/Disconnected: Add BE track (per h11)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r07-h19: K3 toggles BE track (adds when disconnected, removes when direct)
- From state-prediction-r07-h11: Direct relationship triggers removal of inspection pair track
- From state-prediction-r07-h08: K3 may remove tracks connected to B when BE is direct

## Execution Checklist
1. Check if BE is direct (present in tracks)
   - Current tracks include BE → direct relationship
2. Apply K3 effect for direct relationship:
   - Remove BE track
   - Maintain all other tracks (AB, AC, AE, BC, BD, CD)
3. Verify consistency with observed patterns:
   - Matches h19's toggle rule (direct → remove)
   - Matches h11's direct relationship removal rule

## Cautions
- Relationship classification depends on current track state
- Same button may have different effects in different states
- Must verify BE's initial status before applying toggle
- h08 suggests potential for removing other B-connected tracks, but h19/h11 patterns are more consistent with BE toggle

Current observations and environment feedback always override this skill.