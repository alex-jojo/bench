---
name: state-prediction-r07-h03
description: |
  Skill: Button Effects Based on Trajectory Observations with Reused Toggle Logic
---

### Skill: Button Effects Based on Trajectory Observations

**Supported Rules:**  
- **K1 (AB):** Toggles the track **AB** (adds if absent, removes if present).  
- **K2 (CD):** Toggles the track **CD** (adds if absent, removes if present).  
- **K3 (BE):** Toggles the track **BE** (adds if absent, removes if present).  

**Applicability:**  
- The button's effect is determined by the inspection pair, not trajectory-specific rules. For example, pressing **K1** (AB) toggles the direct track between A and B.  
- **K2** (CD) toggles the track **CD**, and **K3** (BE) toggles the track **BE**.  

**Workflow:**  
1. Identify the inspection pair (e.g., "AB" for K1).  
2. [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle]  
3. Update the map state based on the toggle result.  

**Verification:**  
- Confirm the track between the inspection pair stations is toggled.  
- Ensure no other tracks are modified.  

**Constraints / Guardrails:**  
- Only affects the track directly specified by the inspection pair.  
- Does not handle indirect connections or other track modifications.  

**Output:**  
The updated map state with the toggled track between the inspection pair stations.
