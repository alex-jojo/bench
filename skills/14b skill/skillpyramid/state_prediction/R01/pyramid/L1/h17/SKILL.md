---
name: state-prediction-r01-h17
description: |
  Provisional Skill for Instance H17 with toggle reuse
---

### Provisional Skill for Instance H17

**Observations:**
- **K1 (AB)**: Pressing K1 [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle]  
  - Step 1: `AB` removed from `["AB","AC","BC","BD","CD"]` → `["AC","BC","BD","CD"]`.  
  - Step 3: `AB` absent before press, but `AE` added. (Conflicting, but later steps align with toggle behavior for K1.)  
- **K2 (CD)**: Pressing K2 [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle]  
  - Step 2: `CD` removed from `["AC","BC","BD","CD"]` → `["BC","BD","CD"]` (conflict: CD remains, but AC is removed).  
  - Step 7: `CD` absent before press, but `AD` added. (Conflicting, but K2 toggles CD in step 4: `CD` removed from `["BC","BD","CD"]` → `["BC","BD"]`.  
- **K3 (BE)**: Pressing K3 [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle]  
  - Step 4: `BE` added to `["AE","BC","BD","CD"]` → `["AE","BC","BD","BE","CD"]`.  
  - Step 6: `BE` removed from `["AE","BC","BD","BE"]` → `["AE","BC","BD"]`.  

**Supported Rules:**
- **K1 (AB)**: Toggles AB via [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle].  
- **K2 (CD)**: Toggles CD via [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle].  
- **K3 (BE)**: Toggles BE via [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle].  

**Unresolved Cases:**
- Step 0: Pressing K3 (BE) removes DE instead of toggling BE. (Conflict with expected behavior.)  
- Step 2: Pressing K2 (CD) removes AC instead of toggling CD. (Conflict with expected behavior.)  
- Step 3: Pressing K1 (AB) adds AE instead of toggling AB. (Conflict with expected behavior.)  

**Conclusion:**  
The button presses delegate track toggling to [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle] for their assigned inspection pairs (K1: AB, K2: CD, K3: BE). Conflicts in steps 0, 2, and 3 may indicate data errors or untested edge cases. Further evidence is needed to confirm these rules.  

**Trajectory Evidence:**  
- **K3 (BE)**: Confirmed in steps 4 and 6.  
- **K1 (AB)**: Confirmed in step 1.  
- **K2 (CD)**: Confirmed in step 4.  

**Unresolved:**  
- Conflicts in steps 0, 2, 3 suggest potential data inconsistencies or alternative interpretations of the button's effect.
