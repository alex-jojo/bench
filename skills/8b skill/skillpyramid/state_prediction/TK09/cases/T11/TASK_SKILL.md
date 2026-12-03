# Valve Comparison Effect Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks.

## Possible Strategies
1. Verify the comparison state between the connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. Apply the fixed level changes for the specified valve based on the comparison result.
3. Ensure all tanks (including non-connected ones) are updated simultaneously.
4. Clamp all tank levels to zero if negative after applying changes.

## Retrieved Lessons
- **Valve V1 (A & B):** When comparison is EQUAL (A == B), no changes occur to any tanks. This is explicitly stated in the rules and verified through trajectory data.

## Execution Checklist
- **Comparison Check:** Confirm A and B are equal (8 == 8). 
- **Apply Changes:** Since comparison is EQUAL, no adjustments are made to tanks A, B, C, or D.
- **Clamp Values:** All levels are already non-negative, so no clamping is required.
- **Final Output:** Return the original levels [8, 8, 2, 5] as no changes occurred.

## Cautions
- Ensure no other valves are activated; only V1's effect applies.
- Verify the comparison is correctly evaluated before applying changes.
- If unexpected changes occur, recheck the comparison logic and valve assignment.

Current observations and environment feedback always override this skill.