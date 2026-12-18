---
name: state-prediction-r07-h11
description: |
  Skill: Button Edit Rules and Pre-Press Relationship Classification with Reuse
---

### Skill: Button Edit Rules and Pre-Press Relationship Classification

#### **Supported Rules**
1. **K1 (AB)**:  
   - **Edit**: [reuse skill: toggle-inspection-pair-track | when: K1 pressed | provides: toggle AB track]  
   - **Pre-Press Relationship**: Direct (AB is present before the press).  
   - **Applicability**: Observed in trajectory H11 (Step 1), where pressing K1 toggled AB. The pre-press state included AB, confirming a direct connection.  

2. **K3 (BE)**:  
   - **Edit**: [reuse skill: toggle-inspection-pair-track | when: K3 pressed | provides: toggle BE track]  
   - **Pre-Press Relationship**: Disconnected (BE not present before the press).  
   - **Applicability**: Observed in trajectory H11 (Step 3), where pressing K3 toggled BE. The pre-press state lacked BE, indicating no direct connection.  

3. **K2 (CD)**:  
   - **Edit**: [reuse skill: toggle-inspection-pair-track | when: K2 pressed | provides: toggle CD track]  
   - **Pre-Press Relationship**: Indirect (CD is present, but connected via other stations).  
   - **Applicability**: Observed in trajectory H11 (Step 5), where pressing K2 toggled CD. The pre-press state included CD and other tracks, suggesting indirect connectivity.  

#### **Workflow**
1. Identify the inspection pair based on the pressed button (e.g., "AB" for K1).  
2. Determine the pre-press relationship by checking the current map state:  
   - **Direct**: The inspection pair track exists.  
   - **Indirect**: The inspection pair track exists but is part of a larger connected network.  
   - **Disconnected**: The inspection pair track does not exist.  
3. Execute the toggle operation via [reuse skill: toggle-inspection-pair-track] to modify the map state.  

#### **Observations**
- The edit logic is now fully delegated to the canonical `toggle-inspection-pair-track` skill, ensuring consistency and reusability.  
- Pre-press relationships are determined by the presence/absence of the inspection pair track, aligning with the toggle logic.  

#### **Unresolved Cases**
- Dynamic dependencies (e.g., K2's indirect connectivity) may still require contextual analysis, but the core toggle operation is now standardized.  

#### **Citations**
- Trajectory H11 (Steps 1–6) validates the toggle logic for K1, K2, and K3.  
- The terminal reward of 1 confirms the goal was achieved through correct edits.
