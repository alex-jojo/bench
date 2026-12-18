# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1/V2/V3) with a known comparison case (HIGH/LOW/EQUAL) between connected tanks.

## Possible Strategies
1. Identify the target valve (V2) and its connected tanks (B and C)
2. Compare B (8) and C (5) to confirm HIGH case (B > C)
3. Apply V2 HIGH delta vector [0, 0, 0, -1] from valve-delta-rules
4. Update all tanks simultaneously: A=4+0=4, B=8+0=8, C=5+0=5, D=4-1=3
5. Clamp D to 3 (no negative value)

## Retrieved Lessons
- Use valve-delta-rules for standardized delta vectors
- V2 HIGH specifically applies [0, 0, 0, -1] delta
- Always apply deltas to all four tanks simultaneously
- Clamp values to 0 for negative results

## Execution Checklist
- Confirm valve is V2 (connected to B and C)
- Verify B (8) > C (5) for HIGH case
- Apply delta [0, 0, 0, -1] to all tanks
- Calculate new levels: A=4, B=8, C=5, D=3
- Ensure no negative values (D=3 is valid)

## Cautions
- Only V2 is active; V1 and V3 remain unchanged
- Delta applies to all tanks even if not directly connected
- Double-check comparison case calculation (B > C)
- Ensure simultaneous updates to all tanks

Current observations and environment feedback always override this skill.