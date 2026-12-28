# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of four tanks after opening a single valve (V1, V2, or V3) based on the comparison between its assigned tanks and predefined delta vectors.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).
2. **Determine Comparison Case**: Evaluate the relationship between the assigned tanks (EQUAL, HIGH, LOW).
3. **Retrieve Delta Vector**: Use lower-level skills to get the delta vector for the valve and comparison case.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector, clamping negative values to zero.

## Retrieved Lessons
- **Valve V1 (A/B)**: 
  - **Comparison: HIGH (A > B)** → Delta: `[0, +1, 0, 0]` (e.g., [9,8,4,10] → [9,9,4,10]).
- **Valve V2 (B/C)**: 
  - **Comparison: HIGH (B > C)** → Delta: `[0, 0, -1, 0]` (e.g., [7,9,3,7] → [7,9,2,7]).
- **Valve V3 (C/D)**: 
  - **Comparison: HIGH (C > D)** → Delta: `[0, 0, -1, 0]` (e.g., [4,10,7,5] → [4,10,6,5]).

## Execution Checklist
1. **Identify Valve**: Confirm the active valve (V1, V2, or V3).
2. **Determine Comparison Case**: Compare the assigned tanks (e.g., A and B for V1).
3. **Retrieve Delta Vector**: 
   - For V1: 
     - HIGH → `[0, +1, 0, 0]`
     - EQUAL → `[-1, +1, 0, 0]`
     - LOW → `[+1, -1, 0, 0]`
   - For V2: 
     - HIGH → `[0, 0, -1, 0]`
     - EQUAL → `[0, 0, 0, 0]`
     - LOW → `[0, 0, 0, 0]`
   - For V3: 
     - HIGH → `[0, 0, -1, 0]`
     - EQUAL → `[0, 0, 0, 0]`
     - LOW → `[0, 0, 0, 0]`
4. **Apply Delta Vector**: 
   - Update all tanks using `next_state[i] = max(0, before[i] + delta[i])`.

## Cautions
- Ensure the comparison case is correctly calculated before retrieving the delta vector.
- Clamp negative values to zero after applying the delta vector.
- Conflicting rules (e.g., V2 affecting D instead of C) may indicate data inconsistencies or untested cases.
- Use the provided delta vectors only for the specified valve and comparison case.

Current observations and environment feedback always override this skill.