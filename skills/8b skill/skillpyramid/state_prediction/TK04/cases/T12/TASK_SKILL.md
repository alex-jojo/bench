# Valve Comparison Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to all four tanks simultaneously based on the comparison of a valve's connected tanks. This mechanism ensures deterministic state transitions through comparison-driven delta application.

## Possible Strategies
1. Identify the target valve (V2) and its connected tanks (B and C)
2. Compare B (8) and C (3) to determine comparison_case is HIGH (B > C)
3. Retrieve delta vector for V2-HIGH case from rules
4. Apply delta to all tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **Valve V2 (B-C)**: For HIGH comparison case (B > C), delta vector is [0, -1, 0, +1] (B decreases by 1, D increases by 1)
- All changes are applied simultaneously to all tanks
- Levels are clamped to zero if negative

## Execution Checklist
1. **Identify Valve**: Confirmed action is V2 (B-C connection)
2. **Determine Comparison Case**: B=8 > C=3 → HIGH
3. **Retrieve Delta Vector**: V2-HIGH → [0, -1, 0, +1]
4. **Apply Deltas**:
   - A: 2 + 0 = 2
   - B: 8 + (-1) = 7
   - C: 3 + 0 = 3
   - D: 5 + 1 = 6
5. **Clamp Levels**: All values are non-negative

## Cautions
- Assumes delta vector [0, -1, 0, +1] for V2-HIGH based on retrieved skills
- No evidence for other comparison cases (EQUAL/LOW) for V2
- All changes are applied simultaneously to all tanks

Current observations and environment feedback always override this skill.