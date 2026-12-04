# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1/K2/K3) by toggling the inspection pair's track based on their pre-press relationship (direct/indirect/disconnected).

## Possible Strategies
1. Classify the pre-press relationship between the inspection pair stations
2. Toggle the track between the pair (add if absent, remove if present)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- `track-toggle-inspection-pair`: Core logic for toggling inspection pair tracks based on relationship classification
- `state-prediction-r04-h07`: Confirms K2 toggles CD track directly
- `state-prediction-r04-h03`: Emphasizes preserving other tracks unless trajectory-specific exceptions apply

## Execution Checklist
1. Evaluate pre-press relationship for CD pair:
   - Direct (CD track exists) → Remove CD
   - Indirect (connected via other stations) → Add CD
   - Disconnected (no route) → Add CD
2. Confirm current tracks include CD (present)
3. Remove CD from the track list
4. Preserve all other tracks: AB, AC, AD, BD, BE, CE, DE

## Cautions
- Same button may have different effects in different states
- Must verify pre-press relationship before applying toggle
- No secondary track modifications expected for K2 in this scenario

Current observations and environment feedback always override this skill.