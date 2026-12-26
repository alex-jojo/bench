# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve based on pre-opening comparisons and fixed valve effects.

## Possible Strategies
1. **Identify Valve Impact**: Determine the effect of the active valve (V1, V2, or V3) based on the comparison between its assigned tanks.
2. **Apply Valve Effect**: Use the comparison result (HIGH, EQUAL, LOW) to determine how the valve affects the relevant tanks.
3. **Update Tank Levels**: Apply changes simultaneously to all affected tanks, clamping values to zero if negative.

## Retrieved Lessons
- **Valve-Driven Tank Level Adjustments**: For V2 (B and C), if the comparison is EQUAL, no change occurs.
- **Valve Effects Based on Comparison**: For V2 EQUAL, B and C increase by 1. However, this conflicts with the main framework's rule, which states no change for EQUAL.
- **Valve-Driven Tank Level Prediction**: The primary rule for V2 EQUAL is no change, as per the framework's core logic.

## Execution Checklist
- **Compare Assigned Tanks**: For V2, check if B and C are equal.
- **Apply Valve Effect**: 
  - If B > C (HIGH): C increases by 1.
  - If B < C (LOW): B increases by 1.
  - If B = C (EQUAL): No change.
- **Update Tank Levels**: Apply changes simultaneously, clamping to zero if necessary.

## Cautions
- Assumes comparison-based valve effects are consistent across instances.
- Conflicting rules between retrieved skills may require verification with environment feedback.
- The EQUAL case for V2 may have exceptions based on specific trajectories, but the framework's rule is applied here.

Current observations and environment feedback always override this skill.