---
name: state-prediction-tk06-h01
description: |
  Skill: Valve Effects Based on Comparison
---

### Skill: Valve Effects Based on Comparison

**Supported Rules:**
1. **Valve V3 (C and D):**
   - **HIGH (C > D):** C decreases by 1, D increases by 1.
   - **LOW (C < D):** C increases by 1, D decreases by 1.
   - **EQUAL:** No change.
   - *Example:* Trajectory H01, Step 2 (C=3, D=2 → C=2, D=3) and Step 3 (C=2, D=3 → C=3, D=2) align with this rule.

2. **Valve V2 (B and C):**
   - **LOW (B < C):** B increases by 1, C remains unchanged.
   - *Example:* Trajectory H01, Step 4 (B=5, C=2 → B=5, C=3) shows B remains same, C increases by 1. This contradicts the expected rule, suggesting an unresolved case.

3. **Valve V1 (A and B):**
   - **HIGH (A > B):** A increases by 1, B remains unchanged.
   - *Example:* Trajectory H01, Step 5 (A=11, B=5 → A=12, B=5) matches this rule.

**Unresolved Cases:**
- **Valve V2 (B and C) when B > C (HIGH):** No observed example in the trajectory. The rule for V2 is incomplete.
- **Valve V2 (B and C) when B = C (EQUAL):** No observed example in the trajectory. The rule for V2 is incomplete.
- **Valve V1 (A and B) when A < B (LOW):** No observed example in the trajectory. The rule for V1 is incomplete.

**Observations:**
- The trajectory H01 demonstrates consistent behavior for V3, but V1 and V2 have incomplete rules. The unexpected change in A during Step 1 (V2 opened) suggests either a data inconsistency or an untested rule affecting non-connected tanks. 

**Applicability:**
- The rules for V3 are fully supported by the trajectory. Rules for V1 and V2 are partial, requiring further testing. 

**Note:** This skill is based on the provided trajectory and may not generalize to all cases. Unresolved scenarios (e.g., V2's HIGH/EQUAL comparisons) require additional data.
