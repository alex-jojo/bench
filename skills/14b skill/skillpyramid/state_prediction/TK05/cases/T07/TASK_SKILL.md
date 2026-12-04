# Valve Action Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve by evaluating the comparison state between its assigned tanks and applying predefined changes.

## Possible Strategies
1. Identify the valve being opened (V1, V2, or V3) and its assigned tanks.
2. Compare the left and right tanks of the valve to determine the comparison state (HIGH, EQUAL, or LOW).
3. Apply the valve-specific changes dictated by the observed comparison state (rules vary per valve and trajectory).
4. Ensure all changes occur simultaneously and clamp levels to zero if negative.

## Retrieved Lessons
- **valve-action-comparison-based**: Provides a procedural framework for determining valve action effects based on tank comparisons.
- **state-prediction-tk05-h06**: Captures tested rules for V2 (B-C) when B=C (A-1, C+1, D-1) and V1 (A-B) when A < B (A-1, C+1, D 0).
- **state-prediction-tk05-h20**: Confirms V3 (C-D) EQUAL increases D by 1, LOW increases B, C, D by 1, and HIGH decreases B and D by 1.
- **state-prediction-tk05-h09**: Observes V1 (A-B) HIGH decreases A by 1, increases B and D by 1 (e.g., [9,8,9,10] → [8,9,9,11]).

## Execution Checklist
1. **Compare Assigned Tanks**:
   - For V1 (A-B): A (2) > B (1) → HIGH.
2. **Apply V1 HIGH Changes**:
   - Based on observed patterns (e.g., state-prediction-tk05-h09), A decreases by 1, B increases by 1, and D increases by 1. C remains unchanged.
   - New levels: A = 2 - 1 = 1, B = 1 + 1 = 2, C = 7 (unchanged), D = 8 + 1 = 9.
3. **Clamp Negative Values**:
   - All levels are nonnegative; no clamping needed.

## Cautions
- Valve-specific change patterns are environment-dependent and must be inferred from observation.
- Conflicting rules exist for V1 HIGH (some patterns include D+1, others do not). Use the most consistent observed pattern (e.g., state-prediction-tk05-h09).
- Assumes no concurrent valve operations; only the specified valve opens once.

Current observations and environment feedback always override this skill.