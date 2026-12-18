---
name: state-prediction-tk09-h08
description: |
  Skill: Valve Action Rules Based on Tank Comparisons
---

### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **HIGH (A > B):** Delta = `[0, -1, +1, +1]`  
     *Example:* Initial `[7,5,5,2]` → After `[7,4,6,3]` (A=7, B=5 → A > B).  
   - **Applicability:** Confirmed in steps 1, 3, and 5 of trajectory H08.  
   - **Unresolved:** Behavior for **LOW (A < B)** or **EQUAL (A = B)** is untested.

2. **Valve V2 (B-C):**
   - **LOW (B < C):** Delta = `[0, 0, 0, +1]`  
     *Example:* Initial `[7,3,8,4]` → After `[7,3,8,5]` (B=3, C=8 → B < C).  
   - **Applicability:** Confirmed in steps 4, 6, and 7 of trajectory H08.  
   - **Unresolved:** Behavior for **HIGH (B > C)** or **EQUAL (B = C)** is untested.

3. **Valve V3 (C-D):**
   - **HIGH (C > D):** Delta = `[0, 0, +1, 0]`  
     *Example:* Initial `[7,4,6,3]` → After `[7,4,7,3]` (C=6, D=3 → C > D).  
   - **Applicability:** Confirmed in step 2 of trajectory H08.  
   - **Unresolved:** Behavior for **LOW (C < D)** or **EQUAL (C = D)** is untested.

**Key Observations:**
- All deltas apply **simultaneously to all four tanks** (A, B, C, D) regardless of the valve's direct connection.  
- **Negative values** (e.g., `-1`) reduce tank levels, while **positive values** (e.g., `+1`) increase them.  
- **Zero deltas** leave levels unchanged.  
- **Untested cases** (e.g., V1 in LOW or EQUAL) could have different deltas, but this trajectory does not provide evidence to rule them out.  

**Caveats:**  
- This skill is derived from trajectory H08 and applies only to the observed cases.  
- Other scenarios (e.g., valves opened in different sequences or with different comparisons) may require additional rules.
