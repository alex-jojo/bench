---
name: state-prediction-tk07-h02
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons with Reused Atomic Operations
---

### Skill: Valve Effect Rules Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A and B):**
   - **HIGH (B > A):** Increase A by 1, B remains unchanged.
   - **EQUAL (B == A):** Increase both A and B by 1.
   - **LOW (B < A):** Increase B by 1, A remains unchanged.

2. **V2 (B and C):**
   - **HIGH (B > C):** Decrease C by 1, B remains unchanged.
   - **LOW (C > B):** Increase B by 1, C remains unchanged.

3. **V3 (C and D):**
   - **HIGH (C > D):** Increase C by 1, D remains unchanged.
   - **EQUAL (C == D):** Increase C by 1, D remains unchanged.
   - **LOW (D > C):** Decrease D by 1, C remains unchanged.

**Applicability:**
- The rules are derived from observed steps in trajectory **H02** (e.g., V3's effect when C and D are equal or C > D). 
- For **V2**, the rule for **EQUAL (B == C)** is untested (no data in the provided trajectory). 
- For **V3**, the rule for **LOW (D > C)** is untested (no data in the provided trajectory).

**Unresolved Cases:**
- **V2** when **B == C**: No evidence to confirm the effect.
- **V3** when **D > C**: No evidence to confirm the effect.

**Note:** All changes are applied simultaneously, and levels are clamped to zero if negative. The trajectory **H02** successfully reaches the goal with a reward of 1, validating the rules for the tested cases.

## Workflow
[reuse skill: valve-adjustment-based-on-comparison | when: valve opened and comparison known | provides: comparison-driven adjustments]

1. **Determine comparison**: Evaluate the comparison (HIGH, EQUAL, LOW) between the valve's connected tanks.
2. **Trigger adjustment**: Use the shared atomic skill to apply the specified level changes based on the comparison and valve.
3. **Clamp levels**: Ensure all tank levels are non-negative.
4. **Return result**: Output the adjusted [A, B, C, D] after applying the valve's effect.

## Verification
- Confirm the comparison result matches the valve's connected tanks.
- Ensure all changes are applied simultaneously.
- Validate that no tank level is below zero.

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Zero-clamping is mandatory for all tanks.
- Comparison results must be HIGH, EQUAL, or LOW.
