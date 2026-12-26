# Track State Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing a button (K1, K2, or K3) based on the initial connectivity state of its assigned pair.

## Possible Strategies
1. Classify the initial relationship between the inspection pair (direct, indirect, disconnected).
2. Toggle the track between the pair if direct (remove it) or disconnected (add it). For indirect connections, toggle the direct track (add if absent, remove if present).

## Retrieved Lessons
- **state-prediction-r10-h19** confirms that when the inspection pair is disconnected (no route), pressing the button adds a track connecting one station in the pair to another. When directly connected, it removes the track.
- **state-prediction-r10-h12** supports toggling the track between the inspection pair (add if absent, remove if present).
- **state-prediction-r10-h17** notes that button presses consistently toggle the assigned pair's track, though some trajectories show conflicting behavior with unrelated tracks.

## Execution Checklist
1. **Classify Initial Relationship**:
   - Direct: A direct track exists between the pair (e.g., CD is present).
   - Indirect: No direct track, but a route exists through other stations (e.g., C-E-D).
   - Disconnected: No route exists between the pair (e.g., no connection between C and D).

2. **Toggle Track Based on Classification**:
   - **Direct**: Remove the direct track (e.g., CD is removed if present).
   - **Disconnected**: Add the direct track (e.g., CD is added if absent).
   - **Indirect**: Toggle the direct track (add if absent, remove if present).

3. **Update Track Map**:
   - Add or remove the track between the inspection pair as determined.
   - Leave all other tracks unchanged.

## Cautions
- Button behavior depends on the initial connectivity state. Same button may have different effects in different states.
- Conflicting observations exist in some trajectories (e.g., K3 affecting unrelated tracks). Verify initial relationship before applying toggle.
- Ensure the classification (direct/indirect/disconnected) is accurate before applying the rule.

Current observations and environment feedback always override this skill.