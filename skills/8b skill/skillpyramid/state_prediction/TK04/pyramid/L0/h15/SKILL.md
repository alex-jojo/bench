---
name: state-prediction-tk04-h15
description: |
  Skill: Valve Rule Inference from Trajectory H15
---

### Skill: Valve Rule Inference from Trajectory H15

**Supported Rules**  
1. **V1 (A-B):**  
   - **HIGH (A > B):** Δ = [1, 0, -1, +1]  
     *Example:* Step 3 (A=12, B=7 → HIGH) → A↑1, B→7, C↓1, D↑1.  
   - **LOW (A < B):** Untested.  
   - **EQUAL (A = B):** Untested.  

2. **V2 (B-C):**  
   - **HIGH (B > C):** Δ = [0, -1, +1, 0]  
     *Example:* Step 2 (B=8, C=6 → HIGH) → B↓1, C↑1.  
   - **LOW (B < C):** Untested.  
   - **EQUAL (B = C):** Untested.  

3. **V3 (C-D):**  
   - **LOW (C < D):** Δ = [1, 0, +1, -1]  
     *Example:* Step 1 (C=5, D=6 → LOW) → A↑1, C↑1, D↓1.  
   - **HIGH (C > D):** Untested.  
   - **EQUAL (C = D):** Untested.  

**Observations**  
- The delta vectors for each valve depend on the comparison case of their assigned tanks.  
- All changes are applied simultaneously to all four tanks, even if the valve only connects two.  
- The trajectory confirms that opening a valve affects non-connected tanks (e.g., V3 affects A when C < D).  

**Unresolved Cases**  
- Rules for **EQUAL** comparisons (A=B, B=C, C=D) and **LOW** cases for V1 and V2 remain untested.  
- The effect of **HIGH** comparisons for V1 (A > B) and V3 (C > D) is not observed in the given steps.  

**Caveats**  
- This skill is derived from a single trajectory and does not generalize to other scenarios.  
- The delta vectors may vary if other comparison cases are encountered.  

**Example Evidence**  
- Step 8 (V3, C=4, D=9 → LOW): Δ = [1, 0, +1, -1] → A↑1, C↑1, D↓1.  
- Step 3 (V1, A=12, B=7 → HIGH): Δ = [1, 0, -1, +1] → A↑1, C↓1, D↑1.  

This skill provides actionable rules for the observed cases but highlights the need for further testing to cover all comparison scenarios.
