---
name: state-prediction-r11-h02
description: |
  Provisional Skill for Button Actions with Track Toggle Reuse
---

### Provisional Skill for Button Actions with Track Toggle Reuse

**Observed Rules:**
- **K1 (AB)** toggles the presence of the AB track.  
  - *Evidence*: Step 2 (removes AB) and Step 5 (adds AB).  
- **K2 (CD)** toggles the presence of the CD track.  
  - *Evidence*: Step 4 (adds CD) and Step 6 (removes CD).  
- **K3 (BE)** toggles the presence of the BE track.  
  - *Evidence*: Step 3 (adds BE) and Step 7 (removes BE).  

**Relationship Classification Before Press:**
- **Direct**: The assigned pair (e.g., BE for K3) has a direct track present.  
- **Indirect/Disconnected**: No direct track exists, but the pair may be connected via other stations (indirect) or not at all (disconnected).  

**Applicability:**  
- Button actions depend on the relationship of the **assigned pair** (not the entire map). For example:  
  - If the assigned pair (e.g., BE) is **direct**, the button removes it.  
  - If the pair is **indirect** or **disconnected**, the button adds the direct track.  

**Unresolved Cases:**  
- The trajectory shows inconsistencies (e.g., Step 1: K3 removes CE instead of toggling BE). This suggests either:  
  - An error in the example, or  
  - Additional rules not captured by the current observations.  

**Workflow:**  
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).  
2. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track presence between pair]  
3. Classify the relationship between the pair (direct, indirect, disconnected) based on the updated map.  

**Conclusion:**  
The observed behavior supports that each button toggles the track between its assigned pair (AB, CD, BE). However, discrepancies in the trajectory (e.g., Step 1) require further validation.  

**Trajectory ID:** H02  
**Key Observations:**  
- K1 toggles AB (Steps 2, 5).  
- K2 toggles CD (Steps 4, 6).  
- K3 toggles BE (Steps 3, 7).  
- Conflicting behavior in Step 1 (K3 removes CE instead of toggling BE) remains unexplained.
