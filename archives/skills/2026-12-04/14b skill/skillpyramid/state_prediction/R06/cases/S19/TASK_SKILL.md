# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for button K2 (CD pair) based on toggle rules and initial track configuration

## Possible Strategies
1. Check initial presence of CD track
2. Apply K2 button press toggle (add if absent, remove if present)
3. Update track configuration while preserving other tracks
4. Classify CD pair's pre-press relationship (direct/indirect/disconnected)

## Retrieved Lessons
- From state-prediction-r06-h18: K2 toggles the CD track (add if absent, remove if present)
- From state-prediction-r06-h04: K2 may affect tracks connected to C (e.g., AC) in some states
- From state-prediction-r06-h02: K2 can add BC and CD simultaneously in specific contexts

## Execution Checklist
1. **Initial State Check**: Confirm CD track presence in `[AB, AC, AD, BC, BD, CE, DE]` → CD is absent
2. **Apply Toggle**: Pressing K2 adds CD (since it's absent)
3. **Update Tracks**: New configuration becomes `[AB, AC, AD, BC, BD, CE, DE, CD]`
4. **Classify Pre-Press CD Pair**: 
   - C connected to A, B, E
   - D connected to A, B, E
   - C and D connected via A/B/E → **Indirect**

## Cautions
- Button behavior depends on initial state (same button may have different effects)
- K2 might affect other tracks in some states (e.g., AC in h04), but CD toggle is primary
- Verify initial track presence before applying toggle

Current observations and environment feedback always override this skill.