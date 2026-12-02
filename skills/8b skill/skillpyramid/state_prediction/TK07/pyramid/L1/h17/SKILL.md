---
name: state-prediction-tk07-h17
description: |
  Skill: Valve Effect Rules with comparison-based adjustment delegation
---

### Skill: Valve Effect Rules with Comparison Delegation

**Rules for Valve Effects:**
- **V1 (A and B):**
  - **HIGH (A > B):** B decreases by 1.  
    *Example:* Trajectory H17, step 5: A=12 > B=8 → B becomes 7.
  - **LOW (A < B):** A increases by 1.  
    *Example:* Trajectory H17, step 5: A=12 < B=8 (inferred from symmetry).
  - **EQUAL (A == B):** No change observed (untested).
- **V2 (B and C):**
  - **HIGH (B > C):** C decreases by 1.  
    *Example:* Trajectory H17, step 3: B=9 > C=7 → C becomes 6.
  - **LOW (B < C):** B increases by 1.  
    *Example:* Trajectory H17, step 3: B=9 < C=7 (inferred from symmetry).
  - **EQUAL (B == C):** No change observed (untested).
- **V3 (C and D):**
  - **HIGH (C > D):** C increases by 1.  
    *Examples:* Trajectory H17, steps 1–2 and 4: C=5→6, C=6→7.
  - **EQUAL (C == D):** C increases by 1.  
    *Example:* Trajectory H17, step 1: C=5 == D=5 → C becomes 6.
  - **LOW (C < D):** Unobserved; potential rules include D decreases by 1 or C increases by 1 (untested).

**Unresolved Cases:**
- **EQUAL comparisons for V1, V2, and V3** are not tested in the trajectory.
- **LOW comparisons for V3** and **LOW/EQUAL for V1/V2** require further validation.

**Applicability:**
- Rules apply only to observed scenarios. Untested cases may follow different patterns. Always verify with additional data.

## Workflow
1. **Determine comparison state**: Compare the two tanks connected to the opened valve (V1: A vs B, V2: B vs C, V3: C vs D).
2. [reuse skill: valve-adjustment-based-on-comparison | when: comparison state is known | provides: simultaneous tank adjustments with zero-clamping]
3. **Document observations**: Record the comparison result and resulting level changes as per the trajectory's observed patterns.
4. **Handle unresolved cases**: For untested comparisons, note the potential rules and recommend further validation.

## Verification
- Confirm the comparison result matches the valve's connected tanks.
- Ensure the shared skill's adjustments are applied simultaneously.
- Validate that no tank level is below zero.

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Delegates adjustment logic to the shared skill while retaining unique observation patterns.
- Zero-clamping is enforced through the referenced skill.
- Comparison results must be HIGH, EQUAL, or LOW as defined in the shared skill.

## Output
Updated tank levels [A, B, C, D] after applying the valve's comparison-based changes, with zero-clamped values.
