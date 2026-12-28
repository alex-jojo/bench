---
name: state-prediction-r04-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
The button press for `K1` (AB) adds the track AB when it is disconnected and removes it when it is direct. For `K3` (BE), removing BE when it is present (direct) and adding AC when it is disconnected (untested possibility). For `K2` (CD), adding AC when CD is present (indirect).  

**Rules Supported:**  
- `K1`: Adds AB when disconnected (before: no AB), removes AB when direct (before: AB exists).  
- `K3`: Removes BE when direct (before: BE exists), adds AC when disconnected (before: BE not present).  
- `K2`: Adds AC when CD is present (before: CD exists).  

**Unresolved Cases:**  
- `K3`'s edit to add AC when BE is disconnected contradicts the inspection pair (BE) and is untested.  
- `K2`'s edit to add AC when CD is present is not aligned with the inspection pair (CD), suggesting alternative interpretations.  

**Trajectory Evidence:**  
- **H01**: Steps show `K1` toggles AB, `K3` removes BE and adds AC, `K2` adds AC. The terminal reward confirms the goal is reached within the budget.  

**Conclusion:**  
The rules are inconsistent with the inspection pair logic, but the trajectory confirms that `K1` and `K3` have variable effects based on state. `K2`'s behavior remains unexplained.
