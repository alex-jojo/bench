# Track Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press based on the inspection pair's pre-press relationship state (direct, indirect, disconnected).

## Possible Strategies
1. Identify the inspection pair from the action (K1=AB, K2=CD, K3=BE)
2. Classify the pre-press relationship state of the inspection pair:
   - Direct: Track exists between the pair
   - Indirect: No direct track but connected via other stations
   - Disconnected: No route connects the pair
3. Apply the toggle rule based on the button-action and relationship state:
   - Direct: Remove the direct track between the pair
   - Disconnected: Add the direct track between the pair
   - Indirect: Remove a track that is part of the existing indirect path (specific track may vary by button)

## Retrieved Lessons
- From state-prediction-r01-h01: When K3 (BE) is pressed and the pair is directly connected, the BE track is removed. When indirect, a track (e.g., DE) that is part of the existing path is removed.
- From state-prediction-r01-h07: For K3 (BE) in indirect relationships, the system may remove a track like DE that is part of an existing path, even if not directly involved in the inspection pair's indirect path.
- From state-prediction-r01-h19: Direct and disconnected relationships trigger track addition/removal of the inspection pair's direct connection, while indirect cases require path modification.

## Execution Checklist
1. **Identify inspection pair** based on the button pressed (K3 → BE)
2. **Check current tracks** for direct connection between B and E:
   - Current tracks: AB, AC, AD, AE, BC, CE, DE
   - No direct BE track exists
3. **Determine relationship state**:
   - B is connected to E via B-C-E (indirect)
4. **Apply toggle rule** for K3 (BE) with indirect relationship:
   - Remove a track that is part of the existing indirect path (e.g., DE)
5. **Update track map**:
   - Remove DE from the current tracks

## Cautions
- Rule table not provided; assumes standard toggle pattern
- May fail if relationship classification is incorrect
- Indirect relationship handling may vary (e.g., removing different tracks based on environment state)
- Preserves all other tracks unchanged

Current observations and environment feedback always override this skill.