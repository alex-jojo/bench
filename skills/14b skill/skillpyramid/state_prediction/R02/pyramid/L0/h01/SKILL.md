---
name: state-prediction-r02-h01
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observed Rules:**
- **K2 (CD)** toggles the **CD** track:  
  - Pressing K2 when CD is present **removes** it (e.g., step 1: CD removed).  
  - Pressing K2 when CD is absent **adds** it (e.g., step 6: CD not directly involved, but BE added via K3).  
  - **Inconsistency**: Step 2 shows K2 adding **BC** instead of CD, suggesting a possible error in the trajectory or alternative logic.  

- **K3 (BE)** toggles the **BE** track:  
  - Pressing K3 when BE is absent **adds** it (e.g., step 6: BE added).  
  - **Inconsistency**: Step 3 shows K3 adding **DE** instead of BE, conflicting with the inspection pair.  

- **K1 (AB)** appears to remove **CE** in step 5, which is unrelated to its inspection pair (AB). This suggests **no clear rule** for K1 in this trajectory.  

**Unresolved Cases:**  
- **K2** and **K3** have inconsistent effects in steps 2 and 3, respectively.  
- **K1**’s behavior is untestable due to lack of consistent evidence.  

**Supported Rule:**  
- **K3 (BE)** adds **BE** when absent (step 6).  
- **K2 (CD)** removes **CD** when present (step 1).  

**Untested Possibility:**  
- K2 might add **CD** when absent (e.g., step 2 could be an error).  

**Conclusion:**  
The skill supports that **K3 toggles BE** and **K2 toggles CD** under consistent conditions, but **K1’s behavior remains unverified**. Trajectory H01 provides partial evidence for K3 and K2, but inconsistencies in steps 2 and 3 suggest further testing is needed.
