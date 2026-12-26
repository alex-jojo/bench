# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on initial levels, tank comparisons, and fixed adjustment rules.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the target valve (V1: A & B; V2: B & C; V3: C & D).
2. **Evaluate Comparison**: Compare the levels of connected tanks before opening the valve to determine if the comparison is HIGH, LOW, or EQUAL.
3. **Apply Valve Rules**: Use the fixed adjustment rules for the specified valve and comparison type to calculate changes.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V2 (B & C) LOW Comparison**: Based on observed patterns, opening V2 when B < C results in:
  - **A increases by 1**
  - **C decreases by 1**
  - **D decreases by 1**
  - **B remains unchanged**
- **Simultaneous Adjustments**: All changes occur simultaneously, and tank levels are clamped to ≥0 after adjustments.

## Execution Checklist
- **Initial Levels**: [3, 5, 7, 3]
- **Valve**: V2 (connected to B & C)
- **Comparison**: LOW (B=5 < C=7)
- **Apply Adjustments**:
  - A: 3 + 1 = 4
  - B: 5 (unchanged)
  - C: 7 - 1 = 6
  - D: 3 - 1 = 2
- **Final Levels**: [4, 5, 6, 2]

## Cautions
- Ensure the comparison matches the pre-operation tank levels.
- Apply all adjustments simultaneously.
- Clamp levels to ≥0 if necessary.
- Verify the valve's fixed rules for the specific comparison type.
Current observations and environment feedback always override this skill.