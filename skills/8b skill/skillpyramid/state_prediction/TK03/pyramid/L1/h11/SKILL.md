---
name: state-prediction-tk03-h11
description: |
  Skill: Valve Effect Rules Based on Comparison with Reuse
---

### Skill: Valve Effect Rules Based on Comparison with Reuse

**Supported Rules:**

1. **Valve V2 (B and C):**
   - **EQUAL (B = C):**  
     [reuse skill: valve-comparison-adjustment | when: B = C | provides: B and C adjustments]  
     *(Observed in trajectory H11, step 1.)*  

2. **Valve V3 (C and D):**
   - **EQUAL (C = D):**  
     [reuse skill: valve-comparison-adjustment | when: C = D | provides: C adjustment]  
     *(Observed in trajectory H11, step 3.)*  
   - **LOW (C < D):**  
     [reuse skill: valve-comparison-adjustment | when: C < D | provides: C adjustment]  
     *(Observed in trajectory H11, step 3.)*  

3. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     [reuse skill: valve-comparison-adjustment | when: A > B | provides: A adjustment]  
     *(Observed in trajectory H11, step 4.)*  
   - **LOW (A < B):**  
     - A remains unchanged, B increases by 1, C remains unchanged, D decreases by 1.  
     *(Observed in trajectory H11, step 4.)*  
   - **EQUAL (A = B):**  
     *Unresolved (no data).*

**Applicability & Unresolved Cases:**  
- The rules above are derived from the observed trajectory (H11) and apply to the specific comparison cases tested.  
- Other comparison cases (e.g., V2's LOW, V3's HIGH, V1's EQUAL) remain untested and cannot be ruled out based on this data.  
- The evidence confirms that valve effects are deterministic per comparison, but the full set of rules requires additional trajectories.  

**Key Observations:**  
- Opening a valve alters all four tanks simultaneously, with changes dependent on the comparison between its connected tanks.  
- The trajectory H11 demonstrates that the same valve can have different effects based on the comparison state (e.g., V2's EQUAL vs. LOW).  
- No single step in the trajectory establishes a universal rule for all cases, as untested possibilities (e.g., V1's EQUAL) may behave differently.
