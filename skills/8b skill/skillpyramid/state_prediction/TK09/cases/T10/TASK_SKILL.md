# Valve Comparison Effect Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, based on the comparison between its connected tanks.

## Possible Strategies
1. Identify the connected tanks for the specified valve (V1 connects A & B)
2. Verify the comparison state (LOW, EQUAL, or HIGH) between connected tanks
3. Apply the fixed level changes defined for the valve and comparison state
4. Clamp all levels to zero if any calculation results in negative values

## Retrieved Lessons
- Valve V1 (A & B) has specific level change patterns:
  - LOW (A < B): B decreases by 1, C decreases by 1
  - HIGH (A > B): A decreases by 1, C increases by 1, D increases by 1
  - EQUAL (A == B): No changes
- All changes apply simultaneously to affected tanks
- Non-connected tanks (like D for V1) may still be affected as observed in trajectory data

## Execution Checklist
- Confirm valve V1 connects tanks A and B
- Verify initial levels [A=3, B=6, C=2, D=3]
- Determine comparison state: A (3) < B (6) → LOW
- Apply changes for V1 LOW:
  - B = 6 - 1 = 5
  - C = 2 - 1 = 1
  - A and D remain unchanged
- Clamp all levels to zero (no negative values in this case)
- Output final levels [A=3, B=5, C=1, D=3]

## Cautions
- Assumes the retrieved skill contains complete valve effect rules
- Requires accurate comparison state determination
- Changes apply simultaneously to all affected tanks
- Tank levels cannot go below zero

Current observations and environment feedback always override this skill.