# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of all four tanks [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on the comparison state (HIGH, EQUAL, or LOW) of the connected tanks.

## Possible Strategies
Evaluate the comparison state of the valve's assigned tanks, apply valve-specific adjustment rules, and compute new levels while respecting non-negative constraints. The core logic is delegated to the `tank-comparison-level-adjustment` skill, with specific rules for V3-LOW from trajectory H08.

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Provides core logic for evaluating comparison states and applying base adjustments.
- **state-prediction-tk10-h08**: Contains valve-specific adjustment patterns for V3 operations, indicating no changes occur when C < D (LOW).
- **state-prediction-tk10-h20**: Demonstrates handling of LOW comparison cases for V3, but shows inconsistencies requiring validation.

## Execution Checklist
1. Identify the valve action (V3 in this case) and its assigned tanks (C and D).
2. Compare the levels of the assigned tanks (C=4, D=7) to determine the comparison state (LOW).
3. Apply the adjustment rule for V3-LOW: **No changes occur** (as per trajectory H08).
4. Clamp any negative tank levels to 0 (not needed here, as all levels remain non-negative).
5. Return the updated levels: [4, 6, 4, 7].

## Cautions
- Adjustment patterns may vary by valve and comparison state; verify rules against the most relevant trajectory (H08 in this case).
- Inconsistencies exist between trajectories (e.g., H08 vs. H20 for V3-LOW). Use the most supported rule (H08) unless new evidence is available.
- Always clamp tank levels to non-negative values after adjustments.

Current observations and environment feedback always override this skill.