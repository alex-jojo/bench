# Track Classification After K3 Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity classification (direct/indirect/disconnected) for the BE station pair after toggling the BE track via K3 button press when initial tracks are empty.

## Possible Strategies
1. Confirm initial empty track state
2. Apply K3 button press to toggle BE track (absent → present)
3. Classify BE pair as direct since the track exists and no indirect paths are available

## Retrieved Lessons
- **state-prediction-r03-h17**: When BE track is present, classification is direct. When absent and no indirect paths exist, it's disconnected.
- **state-prediction-r03-h14**: Toggling BE track (K3) directly affects the BE pair's connectivity. No other tracks exist initially.
- **state-prediction-r03-h01**: BE track toggle via K3 creates a direct connection when the track is present.

## Execution Checklist
- Verify initial track state is empty (before: [])
- Apply K3 button press to toggle BE track (add BE)
- Confirm BE track is present in updated track state
- Classify BE pair as direct since track exists and no alternative paths exist

## Cautions
- Assumes initial empty track state; no indirect paths exist initially
- No other tracks are present to create alternative routes
- Classification depends solely on direct track presence after toggle