# Predict Track Edit After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 once, based on the pre-press relationship between stations A and B.

## Possible Strategies
1. Analyze current tracks to determine the relationship between A and B (direct, indirect, or disconnected).
2. Apply K1's rule for that relationship from observed patterns in retrieved skills.
3. Modify the track map by adding/removing the specified track while keeping all other tracks unchanged.

## Retrieved Lessons
- From **state-prediction-r08-h13**: When AB is *indirect* (no direct track but connected via other stations), K1 adds AB.
- From **state-prediction-r08-h19**: When AB is *direct* (track AB exists), K1 removes a track connected to A or B (e.g., BC in H19 Step 1).
- From **state-prediction-r08-h02**: No explicit rule for K1 when AB is direct, but patterns suggest removing a connected track.

## Execution Checklist
1. **Check current tracks**: Confirm AB is present (direct relationship).
2. **Identify applicable rule**: For K1 with direct AB relationship, remove a track connected to A or B.
3. **Apply edit**: Based on H19 Step 1, remove BC (a track connected to B).
4. **Update track list**: Remove BC from the before state to get the after state.

## Cautions
- No explicit rule exists for K1 when AB is direct; this is inferred from H19 Step 1.
- The target track to remove (e.g., BC) may vary depending on the current map state.
- If BC is not present, consider other connected tracks like BD or BE.

Current observations and environment feedback always override this skill.