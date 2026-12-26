# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 once, based on the pre-press relationship between stations A and B.

## Possible Strategies
1. Classify the pre-press relationship between A and B (direct/indirect/disconnected)
2. Apply K1's rule for that relationship (from retrieved skills)
3. Modify the track list accordingly

## Retrieved Lessons
- From state-prediction-r10-h13: When K1 is pressed and AB is indirect, BD is added. When AB is direct, no explicit rule exists but some evidence suggests a track connected to A/B may be removed.
- From state-prediction-r10-h01: K1 removes AB when direct (but conflicting evidence exists).
- From state-prediction-r10-h11: K1 removes a track connected to A or B when AB is direct (e.g., AE).

## Execution Checklist
1. **Classify AB relationship**:
   - Direct: AB track exists (confirmed in initial observation)
2. **Apply K1 rule for direct relationship**:
   - Remove a track connected to A or B (e.g., AE)
3. **Update track list**:
   - Remove AE from initial tracks: AB, AC, AD, BC, BD, BE, CD

## Cautions
- Rules for K1 when AB is direct are ambiguous across retrieved skills. Some suggest removing AB directly, others suggest removing a connected track (e.g., AE). 
- The exact target track for removal may vary based on the current map state, but the operation (add/remove) aligns with the relationship.
- This prediction assumes the most consistent pattern from retrieved skills: removing a track connected to A or B when AB is direct.

Current observations and environment feedback always override this skill.