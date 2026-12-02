# Valve-Driven Tank Adjustment via Comparative Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D)
2. Compare C and D levels (before opening) to determine comparison state (LOW)
3. Apply V3's fixed adjustment rules for LOW comparison
4. Calculate new levels with minimum 0 enforcement

## Retrieved Lessons
- **Valve Adjustment Rules**: For V3 (C-D), LOW comparison (C < D) increases the left tank (C) by 1. This is consistent across multiple skills (valve-comparison-adjustment-pattern, state-prediction-tk02-h19, state-prediction-tk02-h08).
- **Simultaneous Updates**: All adjustments happen simultaneously, and negative values are clamped to zero.
- **Comparison Dependency**: Adjustments are strictly based on the comparison state between connected tanks.

## Execution Checklist
- **Identify Connected Tanks**: V3 connects tanks C and D.
- **Compare Levels**: Before opening, C=1 and D=2 → comparison is LOW (C < D).
- **Apply Adjustment**: For LOW comparison with V3, increase C by 1. D remains unchanged.
- **Calculate New Levels**: 
  - A: 8 (unchanged)
  - B: 6 (unchanged)
  - C: 1 + 1 = 2
  - D: 2 (unchanged)
- **Clamp Values**: All levels are non-negative, no clamping needed.

## Cautions
- Assumes correct identification of connected tanks (V3 connects C and D).
- Requires accurate comparison state evaluation (LOW in this case).
- Must apply all adjustments simultaneously to all tanks, not just the connected ones.
- The rule for V3's LOW comparison consistently increases the left tank (C) by 1, as supported by multiple retrieved skills.

Current observations and environment feedback always override this skill.