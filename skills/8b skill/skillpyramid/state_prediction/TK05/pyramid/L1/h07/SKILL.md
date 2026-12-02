---
name: state-prediction-tk05-h07
description: |
  Skill: Valve Behavior Based on Comparison Cases with Reused Logic
---

### Skill: Valve Behavior Based on Comparison Cases with Reused Logic

**Rules Extracted from Observations:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     - A decreases by 1, B increases by 1.  
   - **LOW (A < B):**  
     - A decreases by 1, B remains unchanged.  
   - **EQUAL (A = B):**  
     - Untested; no examples provided.

2. **Valve V2 (B and C):**
   - **LOW (B < C):**  
     - B remains unchanged, C increases by 1.  
   - **HIGH (B > C):**  
     - Untested; no examples provided.  
   - **EQUAL (B = C):**  
     - Untested; no examples provided.

3. **Valve V3 (C and D):**
   - **LOW (C < D):**  
     - C and D each increase by 1.  
   - **HIGH (C > D):**  
     - Untested; no examples provided.  
   - **EQUAL (C = D):**  
     - Untested; no examples provided.

**Key Observations:**
- **V1** and **V3** exhibit consistent behavior for **LOW** comparisons, while **V2** only has data for **LOW**.
- **V1**'s **LOW** case deviates from a symmetric pattern, suggesting unique rules.
- **V2**'s **LOW** case increases only the right tank (C), implying asymmetric adjustments.

**Unresolved Cases:**
- **EQUAL** comparisons for all valves remain untested.
- **HIGH** comparisons for **V2** and **V3** are not observed.
- **V1**'s **EQUAL** case is untested, leaving ambiguity about its behavior.

**Applicability:**
- Use the derived rules for **V1** (HIGH/LOW) and **V3** (LOW) to predict tank changes.
- For **V2** (LOW), apply the rule of increasing C by 1 while keeping B unchanged.
- Avoid using rules for **EQUAL** or **HIGH** cases without additional evidence.

**Example Trajectory (H07):**
- **Step 4 (V2, LOW):**  
  - Before: [3,3,8,10] → B=3, C=8 (LOW).  
  - After: [4,3,9,10] (C increases by 1, A increases by 1).  
  - **Note:** The A increase is unexplained by V2's rules, suggesting potential data inconsistency or unaccounted factors.  

**Workflow:**
1. **Identify Valve and Comparison:**  
   - Determine the valve (V1, V2, or V3) and the comparison result (HIGH, EQUAL, LOW) between its connected tanks.  
2. **Apply Reused Logic:**  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve-specific comparison cases | provides: level adjustments based on comparison result]
   ```  
   - Pass the valve type and comparison result to the shared skill.  
3. **Simultaneous Changes:**  
   - Adjust all affected tanks' levels simultaneously based on the shared skill's output.  
4. **Clamp to Zero:**  
   - If any tank's level drops below zero, set it to zero.  

**Verification:**
- Confirm that the shared skill's adjustments align with the valve-specific rules.  
- Ensure tanks are clamped to zero if levels go negative.  

**Constraints / Guardrails:**
- Only the specified valve's adjustment rules are applied.  
- Other valves remain inactive.  
- No external factors affect the adjustment logic.  

**Output:**
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
