---
name: state-prediction-r12-h20
description: |
  Predicts track map state after button press using relationship checks
---

### Skill Output

**Supported Rule**:  
Pressing a button toggles the track between the stations assigned to it in `inspection_pairs`. If the track exists, it is removed; if it does not, it is added. Other tracks remain unchanged.  

**Applicability**:  
- **K1 (AB)**: Toggles the AB track.  
- **K2 (CD)**: Toggles the CD track.  
- **K3 (BE)**: Toggles the BE track.  

**Workflow**:  
1. [reuse skill: track-relationship-checker | when: assessing station connectivity | provides: direct/indirect/disconnected classification]  
2. Evaluate current map state to determine relationship type of inspection pair  
3. Toggle the track for the assigned pair  
4. Recalculate relationships for affected stations  

**Verification**:  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**:  
- Assumes tracks are undirected (AB = BA).  
- Requires a complete and accurate map state for reliable classification.  
- Does not account for button press effects—only evaluates the current map state.  

**Output**:  
- Updated track configuration after toggle  
- Classification of inspection pair relationship before press
