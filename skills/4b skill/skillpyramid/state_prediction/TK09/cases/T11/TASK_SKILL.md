# Valve Activation Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after activating a single valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) specified in the action.
2. **Determine the comparison case** based on the original tank levels.
3. **Retrieve the delta vector** for the specified valve and comparison case from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values** to zero.

## Retrieved Lessons
- **Valve V1 (A & B):** 
  - **Comparison: EQUAL (A = B)** → Delta: `[0, 0, 0, 0]` (no changes to any tanks).
- **Valve V2 (B & C):** 
  - **Comparison: LOW (B < C)** → Delta: `[0, 0, 0, +1]` (D increases by 1).
- **Valve V3 (C & D):** 
  - **Comparison: EQUAL (C = D)** → Delta: `[-1, -1, +1, 0]` (A and B decrease by 1, C increases by 1).

## Execution Checklist
1. **Identify the valve** (V1 in this case).
2. **Compare tanks A and B** (8 vs 8 → EQUAL).
3. **Apply the delta vector** for V1 and EQUAL: `[0, 0, 0, 0]`.
4. **Update all tanks**:
   - A: max(0, 8 + 0) = 8
   - B: max(0, 8 + 0) = 8
   - C: max(0, 2 + 0) = 2
   - D: max(0, 5 + 0) = 5
5. **Verify** that all values are non-negative.

## Cautions
- Requires access to a rule table for delta vectors.
- Assumes the comparison case is precomputed.
- Conflicting rules in retrieved skills may require further evidence to resolve.
- If the comparison case is not explicitly covered in the rule table, use the default delta of `[0, 0, 0, 0]`.