---
name: state-prediction-r05-h03
description: |
  Skill: Button Press Effects on Track Map with Toggle Reuse
---

### Skill: Button Press Effects on Track Map with Toggle Reuse

**Observed Rules:**
- **K1 (AB):**  
  [reuse skill: toggle-inspection-pair-track | when: button press for AB | provides: toggle AB track based on relationship state]  
- **K2 (CD):**  
  [reuse skill: toggle-inspection-pair-track | when: button press for CD | provides: toggle CD track based on relationship state]  
- **K3 (BE):**  
  [reuse skill: toggle-inspection-pair-track | when: button press for BE | provides: toggle BE track based on relationship state]  

**Applicability:**  
- Button presses strictly modify tracks between assigned inspection pairs (AB/CD/BE) based on relationship state (direct/indirect/disconnected).  
- This resolves prior inconsistencies by leveraging the shared `toggle-inspection-pair-track` logic.  

**Constraints / Guardrails**  
- Assumes inspection pair assignments are correct and relationship states are accurately classified.  
- Does not handle edge cases where button presses might affect unrelated tracks.  

**Verification**  
- Confirm the track between the inspection pair is toggled (removed if present, added if absent).  
- For disconnected states, verify a connecting track is added (direct or via intermediate station).  

**Output**  
- Updated track map with the inspection pair's track toggled based on relationship state.
