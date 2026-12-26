# Predict Track Edit for Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) based on the pre-press relationship (direct/indirect/disconnected) of the inspection pair assigned to that button.

## Possible Strategies
1. Classify the pre-press relationship between the inspection pair's stations (direct, indirect, disconnected)
2. Apply button-specific edit rules based on the relationship classification
3. Modify the track map by adding or removing the target track as defined by the rules

## Retrieved Lessons
- From **state-prediction-r02-h03**: When K2 (CD) is pressed and the inspection pair (C-D) is indirectly connected, the action is to remove track AD.
- From **state-prediction-r02-h15**: K2 (CD) removes AD when the pair is indirectly connected.
- From **state-prediction-r02-h04**: K2 (CD) has a rule that for indirect connections, AD is removed.

## Execution Checklist
1. **Classify the relationship** between the inspection pair (CD for K2):
   - Direct: A track joins C and D
   - Indirect: C and D are connected through other stations
   - Disconnected: No route connects C and D
2. **Apply the rule for K2 (CD)**:
   - If indirect, remove track AD
3. **Update the track map** by removing AD from the current tracks

## Cautions
- This skill assumes consistent button+relationship mapping as observed in training data
- Requires explicit rule table for deterministic edits
- May need environment feedback for ambiguous states (e.g., multiple valid edits)

Current observations and environment feedback always override this skill.