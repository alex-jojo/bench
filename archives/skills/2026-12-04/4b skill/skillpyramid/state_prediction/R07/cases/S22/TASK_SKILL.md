# Track Toggle Prediction for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 (BE) and classify the station pair BE based on connectivity.

## Possible Strategies
1. Identify the inspection pair for K3 (BE).
2. Check if the track BE is currently present in the track map.
3. Toggle the track BE (remove if present, add if absent).
4. Analyze the updated track map to determine the classification of BE (direct, indirect, disconnected).

## Retrieved Lessons
- **state-prediction-r07-h16**: Toggles the track between inspection pair stations based on current state.
- **state-prediction-r07-h17**: Classifies inspection pair stations as direct, indirect, or disconnected.
- **state-prediction-r07-h19**: Confirms that K3 toggles BE, with exceptions noted in trajectory data.

## Execution Checklist
- **Current Tracks**: AB, AE, BC, BD, BE, CE, DE (BE is present).
- **Toggle BE**: Remove BE as it is already present.
- **Updated Tracks**: AB, AE, BC, BD, CE, DE.
- **Classify BE**: Check connectivity after BE is removed.
  - B is connected to A and D.
  - E is connected to C and D.
  - B and E are connected via D (path: B-D-E).
  - Classification: **Indirect**.

## Cautions
- Button press always toggles the same track (BE).
- Track presence determines addition/removal.
- Disconnected states require full reanalysis of connectivity.
- Anomalies in trajectory data (e.g., unexpected track changes) may affect predictions but are handled by the toggle logic.