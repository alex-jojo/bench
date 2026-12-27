# Valve V2 Equal Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks [A, B, C, D] after opening valve V2 in an EQUAL comparison case between tanks B and C.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V2 (connected to tanks B and C).
2. **Determine Comparison Case**: Check if tanks B and C are equal (B == C).
3. **Retrieve Delta Vector**: Access pre-defined rules for V2 in the EQUAL case (e.g., [0, +1, +1, 0] from trajectory H16).
4. **Apply Changes**: Update tanks B and C using the delta vector, and apply zero-clamping to all tanks.
5. **Validate Output**: Ensure all tank levels are non-negative.

## Retrieved Lessons
- **Valve-to-Tanks Mapping**: V2 affects tanks B and C (from benchmark description).
- **Comparison Case Logic**: EQUAL comparison triggers specific delta rules (from state-prediction-tk01-h02).
- **Delta Application**: Changes are applied simultaneously to all tanks, with zero-clamping (from state-prediction-tk01-h16).

## Execution Checklist
- **Confirm Valve**: Action is V2.
- **Check Comparison**: Before state [B, C] = [4, 4] → EQUAL.
- **Access Rules**: Retrieve delta for V2/EQUAL (e.g., [0, +1, +1, 0] from trajectory H16).
- **Apply Delta**: 
  - A: 7 + 0 = 7
  - B: 4 + 1 = 5
  - C: 4 + 1 = 5
  - D: 6 + 0 = 6
- ** Clamp Values**: All values are ≥ 0 → final state [7, 5, 5, 6].

## Cautions
- Requires access to the rule table for valve-specific deltas.
- Assumes the comparison case is correctly identified (B == C).
- If delta rules are unavailable, the skill cannot execute without additional data.
- Always verify the final state against the benchmark's zero-clamping rules.