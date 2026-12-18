# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts water levels in four tanks after opening a specified valve (V1/V2/V3) with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

## Possible Strategies
1. Confirm the valve identity (V2) and comparison case (EQUAL) from the input
2. Retrieve the delta vector for V2 EQUAL from the shared skill
3. Apply the delta vector to all four tanks simultaneously with clamping

## Retrieved Lessons
- **Valve Delta Vectors**: V2 EQUAL uses Δ = [-1, -1, 0, 0] (from valve-delta-vectors-for-comparison-cases)
- **Clamping Rule**: All updates are clamped to ≥0 using max(0, before[i] + delta[i])
- **Vector Application**: Delta vectors affect all four tanks even if not directly connected to the valve

## Execution Checklist
- **Valve Identification**: Confirm action is V2
- **Comparison Validation**: Verify B and C levels are equal (1 = 1)
- **Delta Vector Retrieval**: Use [-1, -1, 0, 0] for V2 EQUAL
- **Simultaneous Updates**:
  - A: 4 + (-1) = 3
  - B: 1 + (-1) = 0
  - C: 1 + 0 = 1
  - D: 9 + 0 = 9
- **Clamping Check**: All values ≥0

## Cautions
- Assumes delta rules are available for V2 EQUAL
- Delta vectors affect all four tanks even if not directly connected
- No evidence for unobserved cases like V2 HIGH or V3 LOW

Current observations and environment feedback always override this skill.