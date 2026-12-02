---
name: state-prediction-tk05-h18
description: |
  Valve Behavior Based on Tank Comparison with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Tank Comparison

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):** A decreases by 1, B increases by 1.
   - **LOW (A < B):** A increases by 1, B decreases by 1.
   - **EQUAL (A = B):** No change (untested).

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** C increases by 1 (B remains unchanged).
   - **LOW (B < C):** B increases by 1 (C remains unchanged).
   - **EQUAL (B = C):** No change (untested).

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** D decreases by 1 (C remains unchanged).
   - **LOW (C < D):** C increases by 1 (D remains unchanged).
   - **EQUAL (C = D):** No change (untested).

**Applicability:**
- These rules are validated by the trajectory **H18**. For example, opening V2 when B > C (e.g., [8,7,3,2] → [8,7,4,2]) consistently increases C by 1. Similarly, V1's effect on A and B during HIGH (e.g., [8,5,5,0] → [7,6,5,1]) matches the observed pattern.

**Unresolved Cases:**
- **Equal comparisons** (A = B, B = C, C = D) are not tested in the given trajectory. The rules for these cases remain unverified and could vary based on unobserved scenarios.

**Example Trajectory:**
- **Step 1 (V2, HIGH):** [8,7,3,2] → [8,7,4,2] (C increases by 1).
- **Step 5 (V1, HIGH):** [8,5,5,0] → [7,6,5,1] (A decreases, B increases).

**Workflow:**
1. **Determine Comparison**: Compare the connected tanks (e.g., A and B for V1) to get HIGH, EQUAL, or LOW.
2. **Apply Adjustment**: 
   ```text
   [reuse skill: tank-comparison-adjustment | when: comparison result and valve type | provides: level changes based on valve rules]
   ```
3. **Simultaneous Changes**: Adjust all affected tanks' levels simultaneously.
4. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.

**Verification:**
- Check that all changes occur simultaneously and are based on the comparison result.
- Ensure tanks are clamped to zero if levels go negative.

**Constraints / Guardrails:**
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.

**Inputs / Expected Context:**
- Current levels of the two tanks connected by the valve (e.g., A and B for V1).
- The comparison result (HIGH, EQUAL, LOW) between the tanks.
- Valve type (V1, V2, or V3) being activated.

**Output:**
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
