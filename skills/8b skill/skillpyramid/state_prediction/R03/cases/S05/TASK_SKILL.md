# Predict Track State After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the BE pair's connectivity state before the press.

## Possible Strategies
1. Analyze the current track state to determine the initial connectivity classification of the BE pair.
2. Apply the K3 button press to toggle the BE track.
3. Predict the updated track state and classify the BE pair's connectivity after the toggle.

## Retrieved Lessons
- **state-prediction-r03-h02**: Button presses toggle tracks (AB, CD, BE) and affect connectivity classifications.
- **state-prediction-r03-h17**: Connectivity classification for BE depends on track presence and indirect paths.
- **state-prediction-r03-h18**: Track toggles are deterministic, and classifications depend on updated map states.

## Execution Checklist
1. **Initial State Check**: Confirm current tracks are AB, AC, AD, AE, BC, CE, DE (BE is absent).
2. **Classification Before Press**: 
   - BE track is absent.
   - Check for indirect paths: B connected to A (AB), A connected to E (AE) → indirect connection exists.
   - Classification: **indirect**.
3. **Apply K3 Press**: Toggle BE track (add BE since it is absent).
4. **Post-Press State**: 
   - BE track is present.
   - Classification: **direct** (track exists directly between B and E).

## Cautions
- Assumes the K3 button press only toggles the BE track (no unintended modifications).
- Initial classification depends on existing indirect paths (e.g., AB + AE).
- Final classification after the press is **direct**, but the task requires classification **before** the press.

Current observations and environment feedback always override this skill.