# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve based on comparison logic between connected tanks, applying fixed adjustment patterns from the retrieved skill.

## Possible Strategies
1. Identify the tanks connected to the target valve (V3 connects C and D)
2. Apply the LOW comparison rule for V3: C decreases by 1, D increases by 1
3. Maintain unchanged levels for non-target tanks (A and B)
4. Ensure all values remain non-negative

## Retrieved Lessons
- Valve V3 (C&D) follows specific adjustment patterns based on comparison results
- The LOW comparison for V3 requires decreasing C and increasing D
- All adjustments happen simultaneously across connected tanks

## Execution Checklist
- Verify the valve action is V3
- Confirm comparison result is LOW (C < D)
- Apply C-1 and D+1 adjustments
- Check for negative values (none required in this case)
- Output final levels [A, B, C, D]

## Cautions
- Ensure correct tank pairing for comparison (V3 affects C/D)
- Verify simultaneous adjustments for all connected tanks
- Apply zero-flooring after all calculations
- No other valves are activated in this scenario

Current observations and environment feedback always override this skill.