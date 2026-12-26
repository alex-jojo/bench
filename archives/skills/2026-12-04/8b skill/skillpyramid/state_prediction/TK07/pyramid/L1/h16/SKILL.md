---
name: state-prediction-tk07-h16
description: |
  Applies validated valve effect rules for specific comparisons, delegating other cases to a shared atomic skill for consistent behavior.
---

# Valve Effect Rules from Observed Trajectory

## Purpose
Applies validated rules for V1's LOW and V2's HIGH/EQUAL comparisons, delegating other cases to a shared atomic skill for consistent behavior.

## When to Use
- When analyzing valve effects with observed trajectory data
- For specific comparisons with validated rules (V1 LOW, V2 HIGH/EQUAL)
- When unresolved cases require fallback to general comparison logic

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Determine comparison**: Check the comparison state between the valve's connected tanks.
2. **Apply specific rules**:
   - [reuse skill: valve-adjustment-based-on-comparison | when: V1 LOW | provides: B decreases by 1]
   - [reuse skill: valve-adjustment-based-on-comparison | when: V2 HIGH | provides: C decreases by 1]
   - [reuse skill: valve-adjustment-based-on-comparison | when: V2 EQUAL | provides: A decreases by 1 and D increases by 1]
3. **Handle unresolved cases**:
   - [reuse skill: valve-adjustment-based-on-comparison | when: unresolved | provides: general adjustment]
   - For V1 HIGH/EQUAL, V2 LOW, V3 comparisons: Use the shared skill's general rules
   - For unobserved tank interactions: Apply the shared skill's default behavior
4. **Clamp levels**: Set any negative tank level to zero.
5. **Return new levels**: Output the adjusted [A, B, C, D] after all changes.

## Verification
- Confirm specific rules match observed trajectory data
- Validate that unresolved cases use the shared skill's general logic
- Ensure no tank level is below zero

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged
- Specific rules apply only to validated cases
- Unresolved cases must use the shared skill's general behavior
- Zero-clamping is mandatory for all tanks

## Output
Adjusted tank levels [A, B, C, D] after applying validated rules and delegating unresolved cases to the shared skill.
