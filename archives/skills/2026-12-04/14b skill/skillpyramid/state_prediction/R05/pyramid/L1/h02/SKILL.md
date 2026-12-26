---
name: state-prediction-r05-h02
description: |
  Skill: Toggle Track Between Inspection Pair Stations (delegated)
---

### Skill: Toggle Track Between Inspection Pair Stations (delegated)

**Supported Rules:**
- Pressing **K1 (AB)**, **K2 (CD)**, or **K3 (BE)** triggers track modification between their assigned inspection pairs.  
  - *Evidence:* Button presses consistently affect tracks between assigned pairs (AB/CD/BE) as documented in trajectory evidence.  

**Applicability:**  
- The button press **triggers a delegated operation** to modify the track between the assigned inspection pair based on their relationship state (direct/indirect/disconnected).  

**Trajectory Evidence:**  
- **H02**:  
  - Step 2: K3 added BE (matches inspection pair).  
  - Step 6: K1 added AB (matches inspection pair).  
  - Step 7: K2 added BC (conflict with inspection pair CD).  

**Workflow:**  
1. Identify the inspection pair assigned to the button press (AB/CD/BE)  
2. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: track toggled based on relationship state]  
3. Verify the updated track map reflects the toggle operation  

**Verification:**  
- Confirm the track between the inspection pair is toggled (removed if present, added if absent)  

**Constraints / Guardrails:**  
- This skill assumes the inspection pair is correctly mapped to the button  
- Does not handle edge cases where button presses affect unrelated tracks  
- Relies on `toggle-inspection-pair-track` to resolve ambiguities in indirect relationship handling  

**Output:**  
- Updated track map with the inspection pair's track toggled based on relationship state
