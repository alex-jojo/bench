---
name: state-prediction-r12-h11
description: |
  Provisional Skill for Instance with CD Toggle Delegation
---

### Provisional Skill for Instance

**Skill:**  
Pressing a button toggles the track between the inspection pair's stations (K1: AB, K2: CD, K3: BE). Observations support this for K1 and K2, with K2's behavior now delegated to a shared atomic skill. K3 shows inconsistencies requiring further validation.

**Evidence:**  
- **K1 (AB):**  
  - Step 6: Pressing K1 added AB (not present before).  
  - Step 7: Pressing K1 removed CE (unrelated to AB; inconclusive).  

- **K2 (CD):**  
  - [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button pressed | provides: toggle CD track based on pre-press relationship]  
  - This replaces prior inconsistent observations (e.g., Step 4) with a verified atomic operation that reliably toggles CD based on relationship state.  

- **K3 (BE):**  
  - Step 2: Pressing K3 added AD (unrelated to BE; conflict).  
  - Step 7: Pressing K3 removed BE (not present before; conflict).  
  - Step 8: Pressing K3 removed AE and CE (unrelated to BE; conflict).  

**Unresolved Cases:**  
- K3's effect is inconsistent with the inspection pair (BE) and appears to modify unrelated tracks (e.g., AD, AE, CE).  
- Prior conflicts for K2 (Step 4) are resolved by the atomic toggle skill.  

**Applicability:**  
- K1 and K2 (via reuse) align with toggling their inspection pairs.  
- K3's behavior requires further testing to confirm or rule out alternative explanations (e.g., modifying other tracks).  

**Cited Trajectory:**  
- **H11** (Steps 1–8).
