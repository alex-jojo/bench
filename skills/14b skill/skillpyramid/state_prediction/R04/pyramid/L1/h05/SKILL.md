---
name: state-prediction-r04-h05
description: |
  Provisional Skill for Instance with Track Toggle Reuse
---

### Provisional Skill for Instance

**Skill:**  
- **K1 (AB):** [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle AB based on pre-press relationship]  
- **K2 (CD):** [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle CD based on pre-press relationship]  
- **K3 (BE):** [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle BE based on pre-press relationship]  

**Observations from Trajectory H05:**  
1. **K3 (BE) in Step 1:** B and E were directly connected (BE present). Pressing K3 removed BE, aligning with the toggle rule.  
2. **K3 (BE) in Step 2:** B and E were disconnected (no route). Pressing K3 added **DE** (not BE), suggesting an untested scenario where the inspection pair rule may not apply.  
3. **K3 (BE) in Step 3:** B and E were indirectly connected (via D). Pressing K3 added **AC**, indicating a potential conflict with the toggle rule.  
4. **K1 (AB) in Step 4:** AB was absent; pressing K1 added AB, consistent with the toggle rule.  
5. **K2 (CD) in Steps 5–6:** Toggled CD (removed then added), consistent with the toggle rule.  
6. **K1 (AB) in Step 7:** Added **CE** (unrelated to AB), suggesting an untested scenario.  
7. **K2 (CD) in Step 8:** Removed AB (unrelated to CD), indicating a potential data inconsistency.  

**Constraints / Guardrails**  
- Relies on [track-toggle-inspection-pair] for core toggle logic  
- Does not handle secondary track modifications (e.g., adding CE/DE)  
- Assumes inspection pair relationship classification is accurate  
- May encounter untested scenarios where unrelated tracks are modified  
- Original trajectory data contains potential inconsistencies (e.g., Step 8)  

**Verification**  
Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press, while acknowledging unresolved cases involving unrelated track modifications.  

**Workflow**  
1. For each button press (K1, K2, K3):  
   a. Evaluate the pre-press relationship between the inspection pair stations using [track-toggle-inspection-pair]  
   b. Execute toggle logic based on relationship state (direct → remove, disconnected → add, indirect → add)  
2. Note and log any secondary track modifications (e.g., CE/DE) that deviate from inspection pair rules.  

**Supported Rules**  
- Core toggle logic for AB, CD, and BE is delegated to [track-toggle-inspection-pair]  

**Unconfirmed Hypotheses**  
- Inspection pair rules may not apply when unrelated tracks are modified  
- Some trajectory steps may contain data inconsistencies or untested edge cases
