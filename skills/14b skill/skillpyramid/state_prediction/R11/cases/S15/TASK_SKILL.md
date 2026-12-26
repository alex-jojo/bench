# Track Prediction for K3 Press (BE Inspection Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 when the inspection pair BE is in a direct relationship (track BE exists).

## Possible Strategies
1. Classify the pre-press relationship between B and E
2. Apply the rule-based edit for K3 when BE is direct
3. Compute the new track state by modifying the existing map

## Retrieved Lessons
- From state-prediction-r11-h05: When BE is direct, pressing K3 removes the BE track (observed in step 1 where BE was removed after pressing K3 when initially present).
- From state-prediction-r11-h10: K3 removes BE when the relationship is direct (confirmed in step 2 of H10).
- From state-prediction-r11-h15: K3 removes BE when direct (step 7 shows BE removal when direct, though AC was added as a secondary effect).

## Execution Checklist
1. Verify the pre-press relationship between B and E:
   - Direct: Track BE exists (confirmed in current tracks: BE is present)
2. Apply the K3 edit for direct relationship:
   - Remove track BE (based on consistent rules across multiple retrieved skills)
3. Update the track map:
   - Remove BE from the current tracks: [AB, AD, AE, BC, BD, CD]

## Cautions
- Rule consistency: While most skills confirm removal of BE when direct, some trajectories show additional effects (e.g., adding AC in H10 step 7). However, the core rule of removing BE remains consistent.
- Environment feedback: If the environment shows a different result, the rule may require re-evaluation, but current evidence supports BE removal.

Current observations and environment feedback always override this skill.