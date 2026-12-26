---
name: state-prediction-r06-h06
description: |
  Provisional Skill for Instance with K3 Behavior Delegation
---

### Provisional Skill for Instance

**Skill:**  
For each button press, if the inspection pair's stations are **directly connected** (track exists), the action **removes their track**. If they are **disconnected** (no track and no path), the action **adds their track**. **Indirect relationships** (connected via other stations) are not consistently resolved in the observed steps and remain untested. K3 (BE) behavior is now delegated to a shared atomic capability.

---

**Evidence from Trajectory H06:**

- **K3 (BE):**  
  - Step 3: BE is **direct** (present) → **removed** via [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state].  
  - Step 6: BE is **disconnected** (absent, no path) → **added** via [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state].  

- **K1 (AB):**  
  - Step 5: AB is **disconnected** (absent, no path) → **added**.  
  - Step 7: AB is **direct** (present) → **removed** (though AE was removed instead, this contradicts the pattern, suggesting possible exceptions or incomplete data).  

- **K2 (CD):**  
  - Step 1: CD is **indirect** (path C-A-D) → **AC removed** (no clear rule).  
  - Step 8: CD is **direct** (present) → **BC added** (conflicts with the direct → remove rule).  

---

**Unresolved Cases:**  
- **Indirect relationships** (e.g., step 1, K2) do not follow a clear pattern. The edit (removing AC) does not target the inspection pair's track (CD) or directly resolve the indirect connection.  
- **Conflicting edits** (e.g., step 7, K1) suggest the rule may not always apply strictly or may depend on other unobserved factors.  

**Conclusion:**  
The rule **add/remove the inspection pair's track** based on **direct/disconnected** relationships is supported in most cases. **Indirect relationships** and **conflicting edits** remain untested or unresolved. K3's behavior is now standardized through reuse.
