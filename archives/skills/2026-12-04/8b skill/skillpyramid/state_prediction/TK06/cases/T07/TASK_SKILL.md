# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve (V1, V2, or V3) based on initial comparisons between connected tanks and fixed adjustment rules.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A & B, V2: B & C, V3: C & D).
2. **Confirm Comparison**: Verify the comparison (HIGH, LOW, EQUAL) between the connected tanks using initial levels.
3. **Apply Valve Rules**: Use the valve-specific rules for the comparison type to calculate changes.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V2 (B & C) EQUAL Case**: When B equals C, A increases by 1, while B, C, and D remain unchanged (confirmed by state-prediction-tk06-h13).
- **General Rules**: Adjustments are applied simultaneously to all affected tanks, and levels are clamped to ≥0 after adjustments.

## Execution Checklist
- **Initial Levels**: [5, 5, 5, 8]
- **Valve**: V2 (connected to B and C)
- **Comparison**: EQUAL (B = C)
- **Adjustment**: 
  - **A increases by 1** (from 5 to 6)
  - **B, C, D remain unchanged** (5, 5, 8)
- **Final Levels**: [6, 5, 5, 8]

## Cautions
- Assumes fixed adjustment rules for EQUAL comparisons; requires explicit valve-specific rules for accurate prediction.
- Ensure no tank level drops below zero after adjustments.
Current observations and environment feedback always override this skill.