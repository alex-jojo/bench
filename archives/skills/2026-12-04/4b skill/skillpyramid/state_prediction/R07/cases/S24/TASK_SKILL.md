# Track Toggle Prediction for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 (BE pair) and classify the connectivity of stations B and E.

## Possible Strategies
1. Check if the BE track exists in the current map.
2. Toggle the BE track (remove if present, add if not).
3. Analyze the updated map to determine if B and E are directly connected, indirectly connected, or disconnected.

## Retrieved Lessons
- **Track Toggle Mechanism**: K3 toggles the BE track (state-prediction-r07-h17).
- **Connectivity Classification**: Use existing tracks to determine if B and E are connected via other stations (state-prediction-r07-h12).

## Execution Checklist
1. **Check BE Track Presence**: The current track map includes BE (from "before": ["AB", "AC", "AE", "BC", "BD", "BE", "CD", "CE", "DE"]).
2. **Toggle BE Track**: Pressing K3 removes BE (since it is already present).
3. **Classify Connectivity**:
   - After removing BE, check if B and E are connected via other tracks.
   - B is connected to C and D; E is connected to C, D, and A.
   - Path: B → C → E or B → D → E.
   - **Classification**: Indirect (no direct track, but connected via other stations).

## Cautions
- The same button (K3) always toggles the BE track, but state-dependent effects may vary.
- Verify track presence before toggling to avoid unintended modifications.
- Current map state overrides any assumptions about track presence.