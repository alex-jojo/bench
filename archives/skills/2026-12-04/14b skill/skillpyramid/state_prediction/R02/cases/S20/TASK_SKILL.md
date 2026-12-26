# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway track configuration after a button press affecting a specific station pair.

## Possible Strategies
1. Analyze initial track configuration
2. Classify inspection pair relationship (direct/indirect/disconnected)
3. Apply button press effect based on classification
4. Generate updated track list while preserving other tracks

## Retrieved Lessons
- From state-prediction-r02-h03: Button presses toggle the track between their assigned inspection pair (K1=AB, K2=CD, K3=BE). This is supported by multiple observations where pressing K2 added/removes CD directly.
- From state-prediction-r02-h13: Confirmed that K2 toggles CD track in consistent cases (step 3 of H13).
- From state-prediction-r02-h04: K2 toggles CD track when present/absent (steps 1 and 8).

## Execution Checklist
1. **Initial Analysis**: Verify current track configuration
   - Current tracks: AB, AC, AD, AE, BC, BD, CE, DE
   - Inspection pair for K2: CD

2. **Relationship Classification**:
   - Check for direct CD track: Not present
   - Check connectivity: C connected to A, B, E; D connected to A, B, E
   - Path exists through A (C-A-D), B (C-B-D), or E (C-E-D)
   - Classification: **Indirect**

3. **Apply Button Press**:
   - K2 toggles CD track
   - Since CD is absent, add CD to the track list

4. **Generate Final Configuration**:
   - All original tracks remain
   - Add CD track
   - Final tracks: AB, AC, AD, AE, BC, BD, CE, DE, CD

## Cautions
- Button behavior depends on pre-press relationship classification
- Same button may have different effects in different states
- Must verify connectivity for indirect classification
- Some trajectories show inconsistent effects (e.g., K2 modifying unrelated tracks), but these are not supported by the most consistent evidence

Current observations and environment feedback always override this skill.