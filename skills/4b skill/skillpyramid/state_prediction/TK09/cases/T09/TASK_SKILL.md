# Predict Valve Effect for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specific valve based on comparison rules and fixed delta vectors.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) specified in the action
2. Compare the two tanks associated with the valve using the before state
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- Valve V3 (C/D) with HIGH (C > D) comparison uses delta [0, 0, +1, 0] (confirmed in h02, h10, h20)
- All valves apply their delta vector to all four tanks, even if only two tanks are associated
- Comparison evaluation must occur before delta application
- Negative values are clamped to zero

## Execution Checklist
1. Identify valve as V3 (from action parameter)
2. Compare tanks C (10) and D (3): C > D → HIGH comparison case
3. Retrieve delta vector for V3-HIGH: [0, 0, +1, 0]
4. Apply delta to all tanks:
   - A: 2 + 0 = 2
   - B: 1 + 0 = 1
   - C: 10 + 1 = 11
   - D: 3 + 0 = 3
5. Clamp values to zero (none needed here)

## Cautions
- Verify delta vector matches both valve and comparison case
- Ensure comparison is evaluated before delta application
- Be aware of potential inconsistencies in delta vectors for untested comparison cases
- Current observations always override skill recommendations