# Valve V3 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 in a LOW comparison case, using derived delta rules from trajectory analysis.

## Possible Strategies
1. Identify valve V3 (assigned to tanks C and D)
2. Compare C (2) and D (3) → LOW (C < D)
3. Apply delta vector [0, 0, -1, +1] from validated rule
4. Apply delta to all tanks simultaneously with clamping

## Retrieved Lessons
- Valve V3 LOW case delta [0, 0, -1, +1] from state-prediction-tk06-h01
- Consistent application of delta to all four tanks
- Zero-boundary constraints for tank levels

## Execution Checklist
- Confirm valve is V3
- Verify comparison case is LOW (C < D)
- Apply delta vector [0, 0, -1, +1] to all tanks
- Clamp negative values to zero

## Cautions
- Inconsistent delta examples in trajectories may require verification
- Always validate delta vectors against observed patterns
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.