---
name: state-prediction-tk05-h19
description: |
  Skill: Valve Action Rules Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A and B):**
   - **HIGH (A > B):** A decreases by 1, B increases by 1.
   - **LOW (A < B):** A decreases by 1, B remains unchanged.
   - **EQUAL (A == B):** Untested (no evidence in trajectory).

2. **V2 (B and C):**
   - **LOW (B < C):** B remains unchanged, C increases by 1.
   - **HIGH (B > C):** Untested (no evidence in trajectory).
   - **EQUAL (B == C):** Untested.

3. **V3 (C and D):**
   - **LOW (C < D):** Both C and D increase by 1.
   - **HIGH (C > D):** Untested.
   - **EQUAL (C == D):** Untested.

**Observations:**
- The trajectory confirms **V1's HIGH and LOW cases** (steps 1, 3, 4, 5) and **V3's LOW case** (steps 2, 6). **V2's LOW case** is validated (step 7).
- **Unresolved cases** include EQUAL comparisons for all valves and the opposite comparison states (e.g., V1's EQUAL or V2's HIGH). These require further testing.

**Applicability:**
- The rules apply to the recorded trajectory (ID: H19). For new scenarios, these rules are valid for the observed cases but cannot guarantee outcomes for untested possibilities.

**Unresolved Cases:**
- **EQUAL comparisons** for any valve (e.g., A == B, B == C, C == D) are not covered in the data. 
- **Opposite comparison states** (e.g., V1's HIGH/LOW reversal) remain untested. 

**Workflow Enhancements:**
[reuse skill: tank-comparison-adjustment | when: valve action processed | provides: comparison-based level adjustment]

## Workflow
1. **Determine Valve and Tanks**: Identify the valve (V1, V2, or V3) and its connected tanks (e.g., A and B for V1).
2. **Compare Tanks**: Use tank-comparison-adjustment to determine if the left tank's level is HIGH (>), EQUAL (=), or LOW (<) compared to the right tank.
3. **Apply Valve-Specific Rules**: 
   - For **V1 (A and B)**: 
     - HIGH: A decreases by 1, B increases by 1.
     - LOW: A decreases by 1, B remains unchanged.
     - EQUAL: Untested.
   - For **V2 (B and C)**: 
     - LOW: B remains unchanged, C increases by 1.
     - HIGH: Untested.
     - EQUAL: Untested.
   - For **V3 (C and D)**: 
     - LOW: Both C and D increase by 1.
     - HIGH: Untested.
     - EQUAL: Untested.
4. **Simultaneous Changes**: Adjust all affected tanks' levels simultaneously using tank-comparison-adjustment.
5. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.

## Verification
- Check that all changes occur simultaneously and are based on the comparison result.
- Ensure tanks are clamped to zero if levels go negative.
- Validate that valve-specific rules are applied correctly for observed cases.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.
- Unresolved cases (EQUAL comparisons, opposite states) are explicitly noted and require further testing.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
