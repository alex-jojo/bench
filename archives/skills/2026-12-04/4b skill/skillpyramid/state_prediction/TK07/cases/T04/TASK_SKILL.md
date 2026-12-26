# Valve V2 Equal Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank levels after opening V2 with an EQUAL comparison between tanks B and C.

## Possible Strategies
1. Identify the valve (V2) and its assigned tanks (B and C).
2. Use the EQUAL comparison result to determine the specific tank-level changes.
3. Apply the changes simultaneously to the affected tanks (A and D) as per the rules.
4. Clamp all tank levels to non-negative values.

## Retrieved Lessons
- **valve-impact-rules**: Defines that for V2 (B/C) with EQUAL comparison, tank A decreases by 1 and tank D increases by 1.
- **valve-impact-rules-framework**: Ensures deterministic, simultaneous changes and clamping to zero if negative.

## Execution Checklist
- **Check comparison result**: Confirm the comparison between B and C is EQUAL.
- **Apply V2 effect**: 
  - Tank A: 2 → 1 (decrease by 1)
  - Tank D: 4 → 5 (increase by 1)
  - Tanks B and C remain unchanged: 4 and 4.
- **Clamp values**: All levels are non-negative, so no adjustments needed.

## Cautions
- Ensure the comparison is explicitly EQUAL before applying the effect.
- Verify that the effect only modifies tanks A and D, not B and C, as per the rules.
- If the comparison were HIGH or LOW, different rules would apply (e.g., HIGH would decrease C by 1).
- Always confirm the valve is V2 and the comparison is correctly identified.