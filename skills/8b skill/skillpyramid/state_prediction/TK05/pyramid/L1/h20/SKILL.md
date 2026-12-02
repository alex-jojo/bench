---
name: state-prediction-tk05-h20
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Logic
---

### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **V3 (C and D):**  
  - **HIGH (C > D):** D decreases by 1.  
  - **EQUAL or LOW (C ≤ D):** D increases by 1.  
  *Example:* In trajectory H20, opening V3 when C=12 and D=10 (HIGH) reduced D to 9. When C=8 and D=9 (LOW), D increased to 10.

- **V1 (A and B):**  
  - **EQUAL (A = B):** A decreases by 1.  
  *Example:* In trajectory H20, opening V1 when A=5 and B=5 (EQUAL) reduced A to 4.  
  *Unresolved:* Behavior for HIGH (A > B) or LOW (A < B) is not observed in the data.

**Unresolved Cases:**
- **V2 (B and C):**  
  - Observed effects include changes to A and C, which are not directly connected to V2. This suggests either an error in the trajectory or a non-standard valve behavior.  
  - No clear pattern for B and C changes based on comparisons (e.g., HIGH, EQUAL, LOW) was identified in the steps.

**Applicability:**  
The rules for V3 and V1 are supported by direct observations in the trajectory. V2's behavior remains unresolved due to inconsistent or ambiguous changes in non-connected tanks. Future tasks should prioritize testing V2's rules with additional data.

[reuse skill: tank-comparison-adjustment | when: valve opens with tank comparison | provides: comparison result (HIGH/EQUAL/LOW)]

## Workflow
1. **Determine Valve Action**: Identify the valve (V1, V2, or V3) and its connected tanks.  
2. **Compare Tanks**: Use the tank-comparison-adjustment skill to determine if the left tank's level is HIGH (>), EQUAL (=), or LOW (<) compared to the right tank.  
3. **Apply Valve-Specific Rules**:  
   - For **V3 (C and D)**:  
     - **HIGH**: D decreases by 1.  
     - **EQUAL or LOW**: D increases by 1.  
   - For **V1 (A and B)**:  
     - **EQUAL**: A decreases by 1.  
     - **HIGH or LOW**: No defined behavior (unresolved).  
   - For **V2 (B and C)**:  
     - Behavior remains unresolved due to inconsistent effects.  
4. **Simultaneous Changes**: Adjust all affected tanks' levels simultaneously.  
5. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.

## Verification
- Confirm that the tank-comparison-adjustment skill handles the comparison logic.  
- Validate that valve-specific rules are applied as defined.  
- Ensure all changes occur simultaneously and are clamped to zero if necessary.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.  
- Other valves remain inactive.  
- The tank-comparison-adjustment skill must be used for comparison logic.  
- No external factors affect the adjustment logic.  
- Unresolved cases (e.g., V2 behavior) are not assumed or inferred.
