# Track Toggle Prediction for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE pair) based on the pre-press relationship classification (direct/indirect/disconnected)

## Possible Strategies
1. Classify BE relationship in initial state
2. Apply toggle operation based on classification:
   - Direct → Remove BE track
   - Indirect/Disconnected → Add BE track
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From "button-press-track-toggle-based-on-relationship": The core rule is that pressing a button toggles the track between the inspection pair's stations based on their pre-press relationship.
- From "state-prediction-r09-h10": Confirmed that when BE is direct (track exists), pressing K3 removes BE.

## Execution Checklist
1. Verify initial track list contains BE (direct relationship)
2. Remove BE from track list
3. Ensure all other tracks (AB, AE, BC, BD, CE, DE) remain unchanged

## Cautions
- Same button may have different effects in different states; verify initial relationship classification before toggling
- Unresolved cases in some skills show anomalies (e.g., adding unrelated tracks), but the core toggle rule is consistently supported by multiple skills

Current observations and environment feedback always override this skill.