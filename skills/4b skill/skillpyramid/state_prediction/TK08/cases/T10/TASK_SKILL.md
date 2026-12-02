# Valve Effect Prediction (TK08-H02)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve (V1, V2, or V3) based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison state (HIGH/EQUAL/LOW) between the assigned tanks
3. Apply the valve-specific effect based on the comparison state
4. Clamp all tank levels to non-negative values

## Retrieved Lessons
- **V2 (B-C) HIGH**: B increases by 1, C decreases by 1 (state-prediction-tk08-h20)
- **Simultaneous changes**: All tank modifications occur at once (valve-effect-inference-abstract)
- **Clamping**: Negative levels are set to zero (state-prediction-tk08-h15)

## Execution Checklist
1. **Valve Identification**: Confirm valve is V2 (B-C)
2. **Comparison Check**: B=6, C=1 → HIGH (B > C)
3. **Apply Effect**:
   - B → 6 + 1 = 7
   - C → 1 - 1 = 0
   - A and D remain unchanged
4. **Clamp Values**: All levels are non-negative (A=0, B=7, C=0, D=5)

## Cautions
- Assumes consistent valve behavior across instances
- Resolves conflicts by prioritizing explicitly documented rules (state-prediction-tk08-h20)
- Current observations override general rules (e.g., trajectory-specific exceptions)
- No changes to tanks not directly involved in the valve's comparison