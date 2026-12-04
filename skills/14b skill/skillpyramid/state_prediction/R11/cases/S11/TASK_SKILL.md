# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after button press, focusing on inspection pair AB (K1)

## Possible Strategies
1. Identify inspection pair from button action (K1 = AB)
2. Check pre-press connection status between A and B
3. Toggle AB track presence based on its current state
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r11-h17: K1 toggles AB track directly when pressed
- From track-toggle-inspection-pair: Only the inspection pair's track is affected
- From state-prediction-r11-h15: Pre-press relationship classification is critical for accurate prediction

## Execution Checklist
1. Verify current tracks: AC, AD, BC, BD, CD, CE, DE
2. Check A-B connection status:
   - Direct track AB: absent
   - Indirect path via C or D: present (A-C-B and A-D-B)
   - Classification: indirect
3. Apply K1 button press:
   - Toggle AB track (add since absent)
   - Maintain all other tracks
4. Final track configuration:
   - AC, AD, BC, BD, CD, CE, DE, AB

## Cautions
- Same button may have different effects based on initial state
- Must verify pre-press connection status before applying toggle
- Indirect connections do not affect the toggle operation

Current observations and environment feedback always override this skill.