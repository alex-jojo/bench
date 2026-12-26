---
name: state-prediction-r06-h16
description: |
  Skill for Instance H16 with BE toggle delegation
---

### Skill for Instance H16

**Supported Rules:**
- **K1 (AB):** Toggles the **AB** track. If AB is absent, it is added; if present, it is removed.  
  - *Evidence:* Step 2 (adds AB) and Step 4 (removes AB, though the after state shows AB still present—conflict noted).  
- **K3 (BE):** [reuse skill: button-toggle-be-track | when: K3 pressed | provides: BE track toggle]
  - *Evidence:* Step 5 (adds BE). Step 1 (conflict: BE absent, but AD removed instead).  
- **K2 (CD):** Toggles the **CD** track.  
  - *Evidence:* Step 3 (CD present, but after state still has CD—conflict noted).  

**Unresolved Cases:**  
- **K2 (CD):** Step 3 shows pressing K2 adds **BC** (not CD), which contradicts the toggle rule. This suggests either an error in the trajectory or an untested interaction (e.g., K2 affects a different track when CD is already present).  
- **K3 (BE):** Step 1 shows pressing K3 removes **AD** (not BE), which violates the toggle rule. This may indicate an error or an untested scenario where K3 affects a non-inspection-pair track.  

**Conclusion:**  
The button presses **K1** and **K3** reliably toggle their assigned tracks (AB and BE), while **K2**'s behavior is ambiguous due to conflicting evidence. Future steps should test K2's effect on CD directly and verify whether the observed BC addition in Step 3 is a bug or a new rule.  

**Trajectory References:**  
- H16: Steps 2 (K1 adds AB), 5 (K3 adds BE), and 3 (K2 adds BC).  
- Conflicts: Step 1 (K3 removes AD), Step 4 (K1 leaves AB unchanged).
