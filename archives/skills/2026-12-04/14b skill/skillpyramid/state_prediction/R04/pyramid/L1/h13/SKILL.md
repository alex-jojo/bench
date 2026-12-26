---
name: state-prediction-r04-h13
description: |
  Provisional Skill for Instance with Track Toggle Reuse
---

### Provisional Skill for Instance

**Skill:**  
Pressing a button toggles the track between its assigned inspection pair using the shared track-toggle logic.

**Supported Rules:**  
- **K1 (AB):** Toggles AB based on pre-press relationship (direct/indirect/disconnected).  
- **K2 (CD):** Toggles CD based on pre-press relationship.  
- **K3 (BE):** Toggles BE based on pre-press relationship.  

**Workflow:**  
[reuse skill: track-toggle-inspection-pair | when: button press (K1/K2/K3) | provides: toggle inspection pair track]  
- Delegates track modification logic to the shared `track-toggle-inspection-pair` skill  
- Evaluates the relationship between the inspection pair stations (direct/indirect/disconnected)  
- Toggles the track between the pair based on the relationship state  

**Unresolved Cases:**  
- **K1 (AB):** Step 2 removes AD (not AB) despite no direct connection to AB. This suggests either an error in the trajectory or an untested rule.  
- **K2 (CD):** Step 1 removes BD (not CD) when CD is absent, conflicting with the toggle rule. This may indicate an untested possibility or data inconsistency.  

**Conclusion:**  
The button press toggles the inspection pair's track (AB, CD, BE) as per the inspection_pairs mapping, using the shared track-toggle logic. Conflicts in steps 1 and 2 suggest untested scenarios or potential errors in the trajectory. Further data would be needed to confirm consistency.  

**Citations:**  
- *Step 3 (H13)*: K2 adds CD.  
- *Step 7 (H13)*: K2 removes CD.  
- *Step 2 (H13)*: K1 removes AD (unrelated to AB).  
- *Step 1 (H13)*: K2 removes BD (unrelated to CD).  

## Constraints / Guardrails
- Secondary track modifications (e.g., AD/BD) are not handled by the shared toggle logic  
- Assumes inspection pair relationship classification is accurate  
- Discrepancies in observed behavior may indicate untested edge cases or trajectory errors
