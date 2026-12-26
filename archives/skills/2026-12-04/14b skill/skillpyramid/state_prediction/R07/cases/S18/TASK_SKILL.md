# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration changes after a button press in a railway network with five stations (A-E).

## Possible Strategies
1. Classify initial relationship status of inspection pair (direct/indirect/disconnected)
2. Apply toggle operation to inspection pair track based on relationship status
3. Preserve all non-inspection pair tracks

## Retrieved Lessons
- **state-prediction-r07-h19**: K3 toggles BE track directly, K1 adds CE when AB is direct
- **state-prediction-r07-h08**: Button effects depend on inspection pair relationship status (direct/indirect/disconnected)
- **state-prediction-r07-h01**: K1 adds AC when AB is disconnected, removes BD when AB is indirectly connected

## Execution Checklist
1. **Classify initial relationship**:
   - Check if AB has a direct track (AB present)
   - Current tracks: AB is present → direct relationship

2. **Apply toggle operation**:
   - For K1 (AB) when direct: 
     - Add a track connected to A or B (e.g., CE based on h19-step2)
     - Do not remove AB directly (contrary to h19-step5 which may be state-dependent)

3. **Preserve other tracks**:
   - Maintain all tracks except those modified by the button press

## Cautions
- Same button may have different effects in different states
- Requires accurate initial relationship classification
- Conflicting evidence exists between retrieved skills (e.g., h19-step2 vs h19-step5 for K1)
- Avoid assuming direct removal of AB when it's present; prioritize adding new tracks

Current observations and environment feedback always override this skill.