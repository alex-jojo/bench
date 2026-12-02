# Valve Effect Inference Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on pre-defined four-tank changes tied to tank comparison states (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the left and right tanks of the valve's assigned pair.
3. Apply the valve's fixed four-tank changes based on the comparison state.
4. Clamp negative values to zero after applying changes.

## Retrieved Lessons
- **V1 (A-B) HIGH**: B increases by 1, A remains unchanged (state-prediction-tk08-h20).
- **Clamping**: Negative values are set to zero (state-prediction-tk08-h07).
- **Valve-specific rules**: Only the valve's assigned tanks are modified (valve-effect-inference-abstract).

## Execution Checklist
1. **Identify Valve**: Confirm the active valve (V1 in this case).
2. **Compare Tanks**: For V1, compare A (4) and B (2). Since A > B, the comparison is HIGH.
3. **Apply Effect**: 
   - B increases by 1 (from 2 → 3).
   - A remains unchanged (4).
   - C and D are not modified by V1.
4. **Clamp Values**: All values are non-negative, so no clamping is needed.
5. **Output Result**: [A', B', C', D'] = [4, 3, 4, 2].

## Cautions
- Assumes consistent valve effect mappings across instances.
- Validates comparison state interpretation (e.g., HIGH = left > right).
- Resolves conflicts by prioritizing explicitly documented rules (e.g., V1 HIGH → B+1).
- If the valve's effect on non-assigned tanks is unclear, assume no changes to unassigned tanks.