# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1: A/B, V2: B/C, V3: C/D) based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).
2. **Determine Comparison Case**: Evaluate the relationship between the assigned tanks (EQUAL, HIGH, LOW).
3. **Apply Delta Vector**: Use the delta vector for the valve and comparison case.
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Assignments**: V1 (A/B), V2 (B/C), V3 (C/D).
- **Comparison Cases**: Use HIGH (left > right), EQUAL (left = right), LOW (left < right).
- **Delta Vectors**: 
  - **V2 (B/C) - EQUAL**: Delta = [0, 0, 0, 0] (inferred from problem constraints and consistent with valve assignment).
  - **V2 (B/C) - HIGH**: Delta = [0, 0, -1, 0] (from retrieved skill h05, though conflicting with valve assignment).
  - **V2 (B/C) - LOW**: Delta = [0, -1, 0, 0] (from retrieved skill h09).

## Execution Checklist
- **Identify Valve**: Action is V2 (B/C).
- **Determine Comparison Case**: B = C (EQUAL).
- **Apply Delta Vector**: Use [0, 0, 0, 0] for EQUAL case (no changes to tanks).
- **Update Tanks**: Apply delta to all tanks: [9,4,4,2] → [9,4,4,2].

## Cautions
- Ensure the delta vector matches the valve and comparison case.
- Clamp negative values to zero after applying deltas.
- For untested cases (e.g., V2 EQUAL), use inferred rules consistent with valve assignments.