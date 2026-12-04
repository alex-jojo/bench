# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press for inspection pairs (AB/CD/BE), considering the relationship state (direct/indirect/disconnected) before the press.

## Possible Strategies
1. Identify the inspection pair from the button press (K1=AB, K2=CD, K3=BE)
2. Classify the relationship between the pair's stations (direct, indirect, disconnected)
3. Apply toggle logic: 
   - Direct → remove the track
   - Indirect/Disconnected → add the direct track (or via intermediate for disconnected)
4. Preserve all other tracks unchanged

## Retrieved Lessons
- From `state-prediction-r05-h01`: Direct relationship removes the track, disconnected adds via intermediate, indirect may add direct track or modify indirect path
- From `toggle-inspection-pair-track`: Core mechanism to toggle track presence between inspection pairs based on relationship state
- From `state-prediction-r05-h07`: Edge case handling for K3 (BE) adding CE instead of BE when disconnected

## Execution Checklist
1. **Classify relationship** between inspection pair stations:
   - Direct: Track exists between the pair
   - Indirect: No direct track but connected through other stations
   - Disconnected: No route exists between the pair
2. **Apply toggle logic**:
   - If **direct**: Remove the track between the pair
   - If **indirect**: Add the direct track between the pair
   - If **disconnected**: Add a track connecting the pair (direct or via intermediate station)
3. **Preserve all other tracks** unchanged
4. **Handle edge cases**:
   - For K3 (BE) when disconnected, verify if CE is added instead of BE
   - Note that indirect cases may show inconsistent behavior (e.g., removing intermediate tracks instead of adding direct)

## Cautions
- The same button may have different effects depending on the current relationship state
- Ensure accurate classification before applying toggle logic
- Do not assume track presence if not explicitly listed in the current state
- Some indirect cases may modify intermediate tracks instead of adding the direct pair track (e.g., K1 removing AC instead of adding AB)

Current observations and environment feedback always override this skill.