# Valve State Adjustment Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels of four tanks (A, B, C, D) after opening a single valve (V1, V2, or V3), based on the comparison state (HIGH, EQUAL, LOW) of the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tanks of the valve to determine the comparison state
3. Apply the predefined delta pattern for the valve and comparison state
4. Clamp any negative levels to zero
5. Return the updated levels for all four tanks

## Retrieved Lessons
- From `valve-comparison-adjustment-pattern`: The adjustment depends on the comparison state of the valve's assigned tanks, with deterministic changes to all tanks.
- From `state-prediction-tk03-h10`: When V2 is opened and B = C (EQUAL), A decreases by 1 and C decreases by 1, with B and D unchanged.
- From `state-prediction-tk03-h19`: Confirms V2's EQUAL case behavior and emphasizes simultaneous application of changes.

## Execution Checklist
1. **Identify valve and tanks**: For V2, compare B (left) and C (right).
2. **Check comparison state**: Given as EQUAL (B=6, C=6).
3. **Apply delta pattern**:
   - A: -1
   - B: 0
   - C: -1
   - D: 0
4. **Clamp negatives**: A becomes max(1-1, 0) = 0.
5. **Final levels**: [0, 6, 5, 8].

## Cautions
- Only applies to single-valve operations; multi-valve scenarios are untested.
- Assumes fixed delta patterns per valve+state; untested states (e.g., V2 LOW) are unknown.
- Negative clamping must be explicitly applied to avoid invalid states.

Current observations and environment feedback always override this skill.