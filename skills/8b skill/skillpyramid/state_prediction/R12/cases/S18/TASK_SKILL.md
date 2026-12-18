# Button Press Track Map Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button using inspection pair rules and current state analysis.

## Possible Strategies
1. Identify the inspection pair for the button (K1 → AB)
2. Determine the pre-press relationship (direct/indirect/disconnected) between the pair
3. Apply the toggle operation based on the relationship
4. Update the track map by adding/removing the target track

## Retrieved Lessons
- **K1 (AB) Toggle Rule**: When AB is present (direct), pressing K1 removes it (from state-prediction-r12-h03)
- **Relationship Classification**: Direct means a track exists between the pair (state-prediction-r12-h02)
- **Track Preservation**: All tracks except the target remain unchanged (problem statement)

## Execution Checklist
1. **Confirm Inspection Pair**: K1 corresponds to AB
2. **Check Current Tracks**: AB is present in the initial observation
3. **Classify Relationship**: AB has a direct track (present)
4. **Apply Toggle**: Remove AB track (per K1 direct relationship rule)
5. **Update Map**: All tracks except AB remain (AC, AD, AE, BC, BD, BE, DE)

## Cautions
- Assumes consistent button behavior as per retrieved rules
- Relies on accurate initial state observation
- No other tracks are modified besides the target track

Current observations and environment feedback always override this skill.