---
name: state-prediction-r07-h17
description: |
  Skill: Button Actions Based on Inspection Pairs with Reused Toggle Logic
---

### Skill: Button Actions Based on Inspection Pairs

#### **Supported Rules**  
1. **K1 (AB)**:  
   - **Action**: [reuse skill: toggle-inspection-pair-track | when: K1 pressed | provides: toggle AB track]  
   - **Applicability**: Always toggles the track between A and B.  
   - **Example**:  
     - Pressing K1 on a map with **AB** removes it.  
     - Pressing K1 again on a map without **AB** adds it.  

2. **K2 (CD)**:  
   - **Action**: [reuse skill: toggle-inspection-pair-track | when: K2 pressed | provides: toggle CD track]  
   - **Applicability**: Always toggles the track between C and D.  
   - **Example**:  
     - Pressing K2 on a map with **CD** removes it.  
     - Pressing K2 again on a map without **CD** adds it.  

3. **K3 (BE)**:  
   - **Action**: [reuse skill: toggle-inspection-pair-track | when: K3 pressed | provides: toggle BE track]  
   - **Applicability**: Always toggles the track between B and E.  
   - **Example**:  
     - Pressing K3 on a map with **BE** removes it.  
     - Pressing K3 again on a map without **BE** adds it.  

#### **Key Insight**  
The inspection pair selects the **relationship** (e.g., BE), and the action toggles the track directly between those stations. This aligns with the shared atomic operation of toggling the inspection pair’s track.  

#### **Constraints / Guardrails**  
- Only affects the track directly specified by the inspection pair.  
- Does not handle indirect connections or other track modifications beyond the inspection pair.  

## Workflow
1. Identify the inspection pair (e.g., "AB" for K1).  
2. Use [reuse skill: toggle-inspection-pair-track | when: button pressed | provides: toggle track] to perform the toggle.  
3. Update the map state to reflect the toggled track.  

## Verification
- Confirm that the track between the inspection pair stations is present or absent based on the toggle action.  
- Ensure no other tracks are modified outside the inspection pair.  

## Output
The updated map state with the toggled track between the inspection pair stations.
