---
name: state-prediction-r03-h17
description: |
  Determines connectivity classification (direct/indirect/disconnected) for BE pair after K3 toggle using track-toggle-mechanism
---

### Skill: Button K3 (BE) Toggle Effect and Connectivity Classification  
**Applicability**: When the button K3 (BE) is pressed, the presence of the BE track is toggled. Before pressing, the classification of the pair BE depends on the current state of the track and the connectivity of the stations.  

**Supported Rules**:  
1. **Direct**: If the BE track is present before the press, the pair is classified as **direct** (e.g., in step 1 of trajectory H17, where BE is present).  
2. **Disconnected**: If the BE track is absent before the press and there is no alternative path connecting B and E, the pair is classified as **disconnected** (e.g., in step 2 of trajectory H17, where BE is removed and E is isolated).  

**Unresolved Cases**:  
- If the BE track is absent but there exists an indirect path (e.g., via other stations), the pair could be **indirect**. However, in the observed trajectory, this scenario does not occur.  
- The classification hinges on the specific track configuration, which may vary in other states.  

**Citations**:  
- Trajectory H17: Step 1 (BE present → direct), Step 2 (BE absent → disconnected).  
- Evidence from the terminal reward (reward=0) shows the button’s effect can fail to achieve the goal, but individual steps (e.g., toggling BE) are valid.  

**Note**: This skill applies to the same instance and assumes the same button-to-track mapping (K3 ↔ BE). Alternative scenarios with different connectivity may yield indirect classifications, but this instance does not include such cases.

[reuse skill: track-toggle-mechanism | when: K3 button press | provides: track presence/absence toggle]

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: K3 button press | provides: track presence/absence toggle]  
2. Analyze the updated track state to classify BE pair as:  
   - **Direct**: If BE track is present (from toggle result)  
   - **Disconnected**: If BE track is absent and no indirect path exists  
   - **Indirect**: If BE track is absent but indirect path exists  

**Verification**  
- Confirm the toggle operation executed successfully via mechanism output  
- Validate classification matches expected connectivity state based on updated track configuration  

**Constraints / Guardrails**  
- Relies on track-toggle-mechanism to ensure deterministic track state changes  
- Assumes no indirect paths exist in the observed instance  
- Does not handle classification for scenarios with alternative connectivity routes
