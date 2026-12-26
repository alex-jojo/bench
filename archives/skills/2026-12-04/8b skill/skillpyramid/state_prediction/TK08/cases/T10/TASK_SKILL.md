# Predict Valve Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1/V2/V3) based on pre-opening comparisons between connected tanks.

## Possible Strategies
1. Verify the comparison state between tanks connected to the target valve
2. Apply the fixed adjustment pattern for the valve's comparison state
3. Clamp all tank levels to zero if they drop below zero

## Retrieved Lessons
- Use consistent rules for V1-V3 with validated patterns from valve-comparison-effects
- Apply adjustments simultaneously for all connected tanks
- Always clamp values to zero after calculations

## Execution Checklist
- Confirm valve action (V2 in this case)
- Verify B > C comparison (current levels: B=6, C=1)
- Apply V2's HIGH rule: B increases by 1, C decreases by 1
- Calculate new levels: 
  - A remains 0 (unaffected by V2)
  - B becomes 6 + 1 = 7
  - C becomes 1 - 1 = 0
  - D remains 5 (unaffected by V2)
- Confirm all levels are nonnegative

## Cautions
- Ensure comparison evaluation happens before applying changes
- Verify zero-flooring for all tanks
- Only one valve opens per action

Current observations and environment feedback always override this skill.