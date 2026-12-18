# Button Press State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button, classifying the pre-press relationship of its inspection pair as direct, indirect, or disconnected.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K1: AB)
2. Check if the track between the pair exists in the current map
3. Classify the pre-press relationship based on track existence and alternate routes
4. Apply the toggle operation to the inspection pair track
5. Predict the resulting track configuration

## Retrieved Lessons
- **K1 (AB)** toggles the AB track (from state-prediction-r02-h07)
- Pre-press relationship classification depends on track presence and alternate routes (button-toggle-inspection-track)
- The same button always performs the same edit (state-prediction-r02-h06)

## Execution Checklist
- **Current Tracks:** AB, AC, AD, AE, BC, BD, BE, CE, DE
- **Inspection Pair:** AB (K1)
- **Track Existence:** AB is present → direct relationship
- **Alternate Routes:** A connected to B via multiple paths (AC/BC, AD/BD, AE/BE)
- **Edit Operation:** Toggle AB (remove since it exists)
- **Post-Press Tracks:** Remove AB, keep all other tracks

## Cautions
- Assume toggle operation unless specified otherwise
- Verify alternate routes for accurate relationship classification
- No unintended edits to non-inspection pair tracks

Current observations and environment feedback always override this skill.