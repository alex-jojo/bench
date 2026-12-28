# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) by determining the pre-press relationship of the inspection pair and applying the button's edit rule.

## Possible Strategies
1. Classify the pre-press relationship of CD (direct/indirect/disconnected) based on existing tracks.
2. Determine if K2 action is add or remove using trajectory patterns and relationship classifications.
3. Apply the edit to the current track list.

## Retrieved Lessons
- **K2 (CD) action**: If the inspection pair is direct (track exists), the edit is to **remove** the track (state-prediction-r03-h13).
- **Pre-press relationship**: CD is directly connected by the existing track CD (state-prediction-r03-h04).
- **Trajectory consistency**: Earlier steps show K2 removes BD (disconnected) and later steps add CD (direct), implying K2 toggles based on state (state-prediction-r03-h05).

## Execution Checklist
- **Classify CD relationship**: CD is directly connected (track exists).
- **Determine K2 action**: Since CD is direct, K2 removes CD.
- **Apply edit**: Remove CD from the current tracks.

## Cautions
- Button actions depend on map state; ensure pre-press relationship is correctly classified.
- Trajectory steps may show inconsistent behavior, but the rule "same button and relationship always select the same edit" applies here.
- Current observations and environment feedback always override this skill.