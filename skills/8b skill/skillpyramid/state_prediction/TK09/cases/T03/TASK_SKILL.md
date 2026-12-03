# Valve Comparison Effect Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve, based on the comparison between its connected tanks.

## Possible Strategies
1. Verify the comparison state between the valve's connected tanks (B vs C for V2).
2. Apply the fixed four-tank level changes defined for the comparison (LOW for V2).
3. Ensure all levels are non-negative after applying changes.

## Retrieved Lessons
- **valve-comparison-effect-rules**: Defines precise changes for each valve and comparison state. For V2 with LOW (B < C), D increases by 1. Other tanks remain unchanged.

## Execution Checklist
- **Input Validation**: Confirm the initial levels [A, B, C, D] and the valve action (V2).  
- **Comparison Check**: For V2, compare B (3) and C (5). Since B < C, the comparison is LOW.  
- **Apply Changes**:  
  - D increases by 1 (8 → 9).  
  - A, B, C remain unchanged (1, 3, 5).  
- **Clamping**: Ensure no tank levels drop below zero (all levels are valid).  

## Cautions
- Only V2 is active; other valves (V1, V3) have no effect.  
- Changes apply simultaneously to all affected tanks.  
- Rules are based on observed trajectories and may not generalize to untested comparisons.  

Current observations and environment feedback always override this skill.