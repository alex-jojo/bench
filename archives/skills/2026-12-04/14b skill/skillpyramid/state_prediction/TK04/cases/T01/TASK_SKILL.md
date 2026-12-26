# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve (V1, V2, or V3) based on pre-action tank comparisons and fixed delta patterns, clamping negative levels to zero.

## Possible Strategies
1. Identify the valve's connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tank levels to determine the comparison state (HIGH/LOW/EQUAL)
3. Apply the valve-specific delta pattern for that comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- The `tank-comparison-based-valve-effect` skill provides core logic for determining comparison states (HIGH/LOW/EQUAL) for valve-connected tanks.
- The `state-prediction-tk04-h18` skill shows that V1 HIGH increases A by 1, decreases C by 1, and increases D by 1, but the LOW case remains untested.
- The `state-prediction-tk04-h10` skill indicates that for V1 LOW (A < B), B increases by +1.
- The `state-prediction-tk04-h04` skill emphasizes the need to clamp negative levels to zero after applying changes.

## Execution Checklist
1. **Compare tanks** for the active valve:
   - V1: Compare A (2) and B (10) → LOW (A < B)
2. **Apply delta pattern** for V1 LOW:
   - Based on `state-prediction-tk04-h10`, increase B by +1
   - No other changes specified for this comparison state in available data
3. **Clamp negative levels** to zero (not needed here)
4. **Final levels**: [2, 11, 0, 8]

## Cautions
- Delta patterns for untested comparison states (e.g., V1 LOW) are inferred from partial data and may not be accurate.
- Negative levels must be explicitly clamped to zero even if not mentioned in the rules.
- Always verify against environment feedback when available.

Current observations and environment feedback always override this skill.