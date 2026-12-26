# Track Edit Predictor for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) based on the pre-press relationship between B and E.

## Possible Strategies
1. Classify the pre-press relationship between B and E (direct/indirect/disconnected)
2. Apply K3's rule for that relationship (from state-prediction-r02-h04)
3. Modify the track map accordingly while preserving all other tracks

## Retrieved Lessons
- From **track-edit-based-on-relationship**: Relationship classification is essential before applying any track modification.
- From **state-prediction-r02-h04**: K3 removes BE when the BE pair is direct (confirmed in step 5 of H13).

## Execution Checklist
1. Verify the current track map contains BE (direct connection between B and E)
2. Confirm the relationship is "direct" since BE is explicitly present
3. Apply K3's rule for direct BE relationship: **remove BE track**
4. Maintain all other tracks (AB, AD, AE, BC, BD, CD)

## Cautions
- Same action (K3) may have different effects based on the pre-press relationship
- Always verify relationship classification before applying edits
- Rule from state-prediction-r02-h04 takes precedence over conflicting edge cases in other skills

Current observations and environment feedback always override this skill.