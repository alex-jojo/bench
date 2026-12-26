---
name: state-prediction-r08-h10
description: |
  Provisional Skill for Button Press Actions
---

### Provisional Skill for Button Press Actions

**Observed Rules from Trajectory H10:**

1. **K1 (AB inspection pair):**
   - **If relationship is *indirect* (A and B not directly connected but linked via E):**  
     → **Add AB.**  
     *Evidence:* Step 1 of H10: Initial state has no AB, but A-E and B-E connect A and B. Pressing K1 adds AB.
   - **If relationship is *direct* (AB already present):**  
     → **Remove BD.**  
     *Evidence:* Step 2 of H10: AB is present, and pressing K1 removes BD (unrelated to AB).

2. **K3 (BE inspection pair):**
   - **If relationship is *direct* (BE present):**  
     → **Remove BE.**  
     *Evidence:* Step 3 of H10: BE is present, and pressing K3 removes it.

3. **K2 (CD inspection pair):**
   - **If relationship is *direct* (CD present):**  
     → **Add AC.**  
     *Evidence:* Step 4 of H10: CD is present, and pressing K2 adds AC.

**Unresolved Cases:**  
- The rule for K1 when the relationship is *direct* (removing BD) is untested in other states.  
- No evidence for K1 when the relationship is *disconnected* (A and B not connected at all).  
- No evidence for K2 or K3 when the relationship is *indirect* or *disconnected*.

**Skill Summary:**  
- **K1:**  
  - *Indirect* (A-B via E): Add AB.  
  - *Direct* (AB present): Remove BD (specific to this trajectory).  
- **K3:** *Direct* (BE present): Remove BE.  
- **K2:** *Direct* (CD present): Add AC.  

**Note:** Rules are provisional and derived from H10. Untested scenarios (e.g., K1 with *disconnected* A-B) remain unresolved.
