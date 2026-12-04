# Track Toggle Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after pressing K2 (CD inspection pair) based on pre-press connectivity

## Possible Strategies
1. Check current CD track status
2. Determine pre-press connectivity between C and D
3. Toggle CD track based on connectivity state
4. Update full track map with CD toggle and unchanged other tracks

## Retrieved Lessons
- The "button-toggle-inspection-pair-track" skill establishes the core rule: toggle the inspection pair track based on pre-press connectivity (add if disconnected/indirect, remove if direct)
- Trajectory H01 shows K2 adding CD when disconnected (step 3) and removing CD when direct (step 4)
- Anomalies like step 8 in H18 (K2 adding AC instead of CD) are noted but do not invalidate the core rule

## Execution Checklist
1. Verify current track map: AB, AC, AD, BC, BD, CE, DE
2. Check CD track status: Not present (disconnected)
3. Check C-D connectivity: 
   - C connected to A, B, E
   - D connected to A, B, E
   - Paths: C-A-D, C-B-D, C-E-D
   - Classification: Indirect (connected via other stations)
4. Apply toggle rule: Add CD track (since indirect/disconnected)
5. Maintain all other tracks: AB, AC, AD, BC, BD, CE, DE remain unchanged

## Cautions
- Same button may have different effects based on initial connectivity state
- Must verify pre-press relationship before toggling
- Anomalies like unintended track modifications (e.g., adding AC instead of CD) have been observed but are not part of the core rule

Current observations and environment feedback always override this skill.