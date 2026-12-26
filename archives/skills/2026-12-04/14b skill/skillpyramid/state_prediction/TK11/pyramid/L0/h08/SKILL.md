---
name: state-prediction-tk11-h08
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H08:**

1. **V1 (A-B):**
   - **HIGH (A > B):** B increases by 1.  
     *Example: Step 2: A=9, B=8 → B becomes 9.*
   - **EQUAL (A = B):** A decreases by 1, B increases by 1.  
     *Example: Step 3: A=9, B=9 → A=8, B=10.*
   - **LOW (A < B):** A increases by 1, B decreases by 1, D increases by 1.  
     *Example: Step 6: A=8, B=9 → A=9, B=8, D=4.*

2. **V2 (B-C):**
   - **HIGH (B > C):** D decreases by 1.  
     *Examples: Steps 4 and 7: B=10/C=7 or 8/C=6 → D=3.*

3. **V3 (C-D):**
   - **HIGH (C > D):** B decreases by 1, C decreases by 1.  
     *Examples: Steps 1 and 5: C=8/D=4 or 7/D=3 → B=8→7, C=8→7 or 7→6.*

**Applicability & Unresolved Cases:**
- The above rules are **supported** by the trajectory's steps (H08).  
- **Untested possibilities** include V2 in EQUAL/LOW cases and V3 in EQUAL/LOW cases.  
- No evidence rules out these untested scenarios, as the trajectory does not cover them.  

**Note:** This skill applies only to the valve-comparison cases observed in H08. Other instances may require further validation.
