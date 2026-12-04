# Track State Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration after pressing K2 (CD inspection pair) in a 5-station network with undirected tracks.

## Possible Strategies
1. Analyze initial connectivity between C and D
2. Classify relationship as direct/indirect/disconnected
3. Apply button-specific rules from retrieved skills
4. Compute resulting track configuration

## Retrieved Lessons
- **state-prediction-r07-h08**: K2 (CD) removes BD when CD is directly connected. When disconnected, adds BE.
- **state-prediction-r07-h09**: K2 (CD) adds BE when CD is disconnected.
- **state-prediction-r07-h15**: K2 (CD) removes AD when CD is indirectly connected (via B).

## Execution Checklist
1. **Classify CD relationship**:
   - Current tracks: BC, BD, CE, DE
   - C-D path: C-B-D (indirect)
   - Classification: **indirect**

2. **Apply K2 rule**:
   - From **state-prediction-r07-h15**: When CD is indirectly connected (via B), pressing K2 removes AD.
   - From **state-prediction-r07-h09**: When CD is disconnected, K2 adds BE (not applicable here).

3. **Compute result**:
   - Remove AD from initial tracks
   - Final tracks: AB, AE, BC, BD, BE, CE, DE

## Cautions
- Button behavior depends on initial relationship state (direct/indirect/disconnected)
- Same button may have different effects in different states
- Must verify all possible connection paths between stations
- Some rules (e.g., K2 removing AD when CD is indirect) are based on limited trajectory evidence

Current observations and environment feedback always override this skill.