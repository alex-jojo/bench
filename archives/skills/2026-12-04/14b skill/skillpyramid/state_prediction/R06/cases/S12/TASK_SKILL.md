# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway network button presses (class: state_prediction)

## Possible Strategies
1. Identify the inspection pair for the pressed button (K2 → CD)
2. Check if the inspection pair's track exists in the current configuration
3. Toggle the track's presence (add if absent, remove if present)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r06-h17: Button presses toggle the inspection pair's track if present, but may affect other tracks when the pair is disconnected/indirect
- From state-prediction-r06-h04: When CD pair is indirect (no direct CD track), pressing K2 removes a track connected to C (e.g., AC)
- From state-prediction-r06-h18: K2 toggles CD track directly when present, but may show inconsistencies in some examples

## Execution Checklist
1. **Classify CD pair before press**:
   - Current tracks include CD → classification: direct
2. **Determine toggle action**:
   - CD is present → remove CD
3. **Preserve all other tracks**:
   - AB, AC, AD, BD, BE, CE, DE remain unchanged

## Cautions
- The same button may have different effects depending on initial state (e.g., K2 removes CD when present, but may remove AC when CD is absent and C is connected to A)
- Some trajectories show K2 affecting non-CD tracks (e.g., AC, DE) when CD is not present or indirectly connected
- Always verify current track presence before applying toggle logic

Current observations and environment feedback always override this skill.