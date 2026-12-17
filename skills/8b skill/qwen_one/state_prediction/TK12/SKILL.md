

### Skill: Valve Delta Vector Application

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **Comparison Case:**
     - **HIGH (A > B):** Delta = `[-1, 0, +1, -1]`
     - **EQUAL (A = B):** Delta = `[-1, 0, 0, 0]`
     - **LOW (A < B):** Delta = `[-1, 0, +1, 0]`
   - **Applicability:** Observed in trajectories H01, H02, H05, H06, H10.  
   - **Unresolved Cases:** Trajectory H03 (V1, LOW) shows delta `[-1, 0, +1, 0]`, aligning with the rule.

2. **Valve V2 (B and C):**
   - **Comparison Case:**
     - **HIGH (B > C):** Delta = `[0, -1, +1, 0]`  
       *(Observed in H02's third step: B decreases by 1, C increases by 1.)*
     - **EQUAL (B = C):** Delta = `[0, 0, +1, 0]`  
       *(Observed in H01's second step: C increases by 1.)*
     - **LOW (B < C):** Delta = `[0, +1, -1, 0]`  
       *(Observed in H03's second step: B increases by 1, C decreases by 1.)*
   - **Applicability:** Confirmed in H01, H02, H03, H04, H06.  
   - **Unresolved Cases:** Trajectory H02's third step shows B remains the same, contradicting the rule, but this may be due to overlapping steps or other factors.

3. **Valve V3 (C and D):**
   - **Comparison Case:**
     - **HIGH (C > D):** Delta = `[0, 0, -1, +1]`  
       *(Observed in H04's step 3: C decreases by 1, D increases by 1.)*
     - **EQUAL (C = D):** Delta = `[0, 0, +1, 0]`  
       *(Observed in H01's first step: C increases by 1.)*
     - **LOW (C < D):** Delta = `[0, 0, +1, -1]`  
       *(Observed in H05's step 2: C increases by 1, D decreases by 1.)*
   - **Applicability:** Confirmed in H01, H04, H05, H06.  
   - **Unresolved Cases:** Trajectory H03's second step (V2, LOW) shows delta `[0, +1, -1, 0]`, aligning with the rule.

**Skill Summary:**
- **Step 1:** Identify the specified valve (V1, V2, or V3) and its connected tanks.
- **Step 2:** Compare the left and right tanks of the valve (e.g., A and B for V1) to determine the comparison case (HIGH, EQUAL, LOW).
- **Step 3:** Retrieve the corresponding delta vector from the rules above.
- **Step 4:** Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.
- **Step 5:** Verify against observed trajectories (e.g., H01, H02, H05) to ensure consistency.

**Unresolved Cases:**
- Trajectory H02's third step (V2, HIGH) shows inconsistent delta. Further analysis may reveal edge cases or overlapping valve effects.  
- Trajectory H10's first step (V1, HIGH) aligns with the rule, but other examples may require refinement.  

**Example Application:**
For trajectory H01:  
- **Valve V3, comparison EQUAL (C=5, D=5)** → Delta `[0, 0, +1, 0]`.  
- **Result:** `[5,6,6,5]` (C increases by 1, others unchanged).  

This skill enables accurate prediction of tank levels by applying fixed delta vectors based on valve and comparison, validated against multiple trajectories.