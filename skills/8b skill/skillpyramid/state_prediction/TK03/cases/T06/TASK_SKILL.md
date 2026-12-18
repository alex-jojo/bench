# Valve State Prediction (TK03-H06)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve by applying comparison-based delta vectors to all tanks.

## Possible Strategies
1. Identify the target valve (V2) and its connected tanks (B-C)
2. Compare B and C levels to determine comparison_case (LOW)
3. Retrieve delta vector for V2 and LOW case
4. Apply delta vector to all four tanks with clamping

## Retrieved Lessons
- Use delta vector [-1, -1, +1, 0] for V2 LOW case (B < C)
- Apply changes simultaneously to all tanks
- Clamp negative values to zero

## Execution Checklist
1. Confirm valve is V2 (B-C connection)
2. Verify B (4) < C (8) for LOW comparison
3. Apply delta vector [-1, -1, +1, 0] to [2, 4, 8, 3]:
   - A: 2 + (-1) = 1
   - B: 4 + (-1) = 3
   - C: 8 + 1 = 9
   - D: 3 + 0 = 3
4. Validate all levels are non-negative

## Cautions
- Ensure correct tank comparison for valve assignment
- Verify delta vector specificity to comparison_case
- No clamping needed in this case

Current observations and environment feedback always override this skill.