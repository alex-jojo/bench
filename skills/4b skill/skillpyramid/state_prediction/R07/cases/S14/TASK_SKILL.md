# Track Toggle Prediction for Inspection Pairs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map state after pressing inspection pairs (AB, CD, BE) by toggling tracks based on their current presence. Determines the classification (direct, indirect, disconnected) of the inspected pair post-toggle.

## Possible Strategies
1. Identify the inspection pair associated with the button press (K3: BE).
2. Toggle the track between the pair's stations (BE) based on its current state.
3. Analyze the updated track map to determine connectivity classification.

## Retrieved Lessons
- **state-prediction-r07-h17**: Track toggle logic for inspection pairs (AB, CD, BE).
- **state-prediction-r07-h12**: Classify pairs as direct/indirect/disconnected based on track presence.
- **state-prediction-r07-h02**: State transition mechanism for button presses.

## Execution Checklist
1. **Current Track State Check**: BE is present in the initial track map (AB, AC, AE, BC, BD, BE, CD).
2. **Toggle Track**: Remove BE as K3 press toggles its presence.
3. **Updated Track Map**: Tracks are AB, AC, AE, BC, BD, CD (BE removed).
4. **Connectivity Analysis**: 
   - B is connected to A (AB), and A is connected to E (AE). 
   - No direct track between B and E, but an indirect path exists via A.
5. **Classification**: BE is classified as **indirect**.

## Cautions
- Button press always toggles the track for the assigned pair (BE).
- Track removal may alter connectivity classification, requiring reevaluation of indirect paths.
- Ensure no other tracks are modified beyond the inspection pair's mapping.