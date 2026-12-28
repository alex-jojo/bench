# Valve Rule Application for Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, using pre-defined rules based on tank comparisons.

## Possible Strategies
1. Identify the target valve (V1, V2, or V3) from the action input.
2. Determine the comparison case (HIGH, EQUAL, or LOW) between the two tanks affected by the valve.
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Rule Abstract Pattern**: Use comparison-based delta vectors for valve operations.
- **Valve Rules from Trajectory H11**: Apply specific delta changes for V2 when comparison is LOW.
- **State Prediction H18**: Validate delta application consistency across tank pairs.

## Execution Checklist
1. **Identify Valve**: Confirm the action input specifies V2 (tanks B and C).
2. **Determine Comparison**: Compare B (0) and C (10) → LOW.
3. **Retrieve Delta Vector**: 
   - For V2 and LOW comparison, delta = [0, 0, +1, 0] (example pattern from trajectory analysis).
4. **Apply Changes**:
   - A: max(0, 5 + 0) = 5
   - B: max(0, 0 + 0) = 0
   - C: max(0, 10 + 1) = 11
   - D: max(0, 5 + 0) = 5
5. **Output Result**: [5, 0, 11, 5]

## Cautions
- Delta vectors are environment-specific; use only those provided in the rule table.
- Changes apply simultaneously to all tanks, not sequentially.
- Always clamp results to zero to prevent negative levels.
- This skill assumes the rule table is accessible; adapt if rules are dynamically generated.