---
name: state-prediction-r03-h01
description: |
  Evaluates connectivity classification after K3 (BE) toggle using track toggle mechanism
---

### Skill: State Prediction Rule 03 H01

**Purpose**  
Determines the connectivity classification (direct/indirect/disconnected) between stations after toggling the BE track via K3 button press.

**When to Use**  
- When the K3 button is pressed, to assess connectivity changes for the BE pair.  
- After the track toggle operation completes, to classify the pair's connection status.  

**Inputs / Expected Context**  
- The current track configuration (presence/absence of all tracks).  
- The inspection_pair mapping (K3 → BE).  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: K3 pressed | provides: toggle BE track]  
2. Evaluate connectivity classification (direct/indirect/disconnected) based on the updated map state.  
3. Consider indirect routes (e.g., via A or C) if the BE track is removed.  

**Verification**  
- Confirm the BE track's presence/absence has changed after K3 press.  
- Validate classification logic accounts for indirect paths when BE is removed.  

**Constraints / Guardrails**  
- Assumes track toggle operation is deterministic (presence → absence, absence → presence).  
- Does not handle cases where multiple routes exist between B and E.  

**Output**  
- Classification result (direct/indirect/disconnected) for the BE pair.  
- Note if indirect connectivity persists despite BE track removal.
