---
name: state-prediction-tk05-h08
description: |
  Skill: Valve Effects Based on Tank Comparisons (reusing shared logic)
---

### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A & B):**
   - **EQUAL (A = B):** A decreases by 1, B remains unchanged.  
     *Example:* Trajectory H08 (steps 1 and 3) shows A=6→5 and A=5→4 when A and B are equal.

2. **Valve V2 (B & C):**
   - **LOW (B < C):** C increases by 1, B remains unchanged.  
     *Example:* Trajectory H08 (step 4) shows C=10→11 when B=5 < C=10.  

3. **Valve V3 (C & D):**
   - **HIGH (C > D):** D decreases by 1, C remains unchanged.  
     *Example:* Trajectory H08 (steps 2, 6, 7) shows D=3→2, D=2→1, and D=1→0 when C > D.  

**Unresolved Cases:**
- **V1:** No examples of **HIGH (A > B)** or **LOW (A < B)** to infer rules.  
- **V2:** No examples of **HIGH (B > C)** or **EQUAL (B = C)** to infer rules.  
- **V3:** No examples of **LOW (C < D)** or **EQUAL (C = D)** to infer rules.  

**Observations Rule Out:**
- **V1:** When A and B are equal, A decreases by 1 (confirmed).  
- **V3:** When C > D, D decreases by 1 (confirmed).  
- **V2:** When B < C, C increases by 1 (confirmed).  

**Applicability:**  
These rules apply only to the observed cases in the trajectory. Other scenarios require further testing.  

**Note:** The skill assumes no external changes to tanks not assigned to the valve (e.g., A remains unchanged when V2 is opened). Discrepancies in steps (e.g., A changing in V2 steps) may indicate data inconsistencies or unmodeled effects.

## Workflow
1. **Determine Valve and Comparison**: Identify the valve (V1, V2, or V3) and the comparison (HIGH, EQUAL, LOW) between its connected tanks.  
2. **Trigger Shared Logic**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve comparison | provides: level adjustments]
   ```  
   Pass the valve identifier and comparison result to the shared skill.  
3. **Apply Valve-Specific Rules**:  
   - For **V1 (A & B)**:  
     - **EQUAL**: A decreases by 1, B remains unchanged.  
   - For **V2 (B & C)**:  
     - **LOW**: C increases by 1, B remains unchanged.  
   - For **V3 (C & D)**:  
     - **HIGH**: D decreases by 1, C remains unchanged.  
4. **Simultaneous Changes**: Adjust all affected tanks' levels simultaneously.  
5. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.  

## Verification
- Confirm that the shared skill's adjustments align with the valve-specific rules.  
- Ensure tanks are clamped to zero if levels go negative.  

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.  
- Other valves remain inactive.  
- No external factors affect the adjustment logic.
