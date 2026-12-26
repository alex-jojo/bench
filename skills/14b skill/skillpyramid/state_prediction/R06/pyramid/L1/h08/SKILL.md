---
name: state-prediction-r06-h08
description: |
  Provisional Skill with K3 Behavior Delegated
---

### Provisional Skill

**Skill:**  
When the inspection pair is **BE (K3)**, the button press modifies the track map based on the pre-press relationship between B and E. This behavior is now delegated to a shared atomic capability:

[reuse skill: k3-be-relationship-edit | when: pressing K3 with BE inspection pair | provides: modify BE track based on B-E relationship state]

**Unresolved Cases:**  
- Other buttons (K1, K2) show inconsistent edits (e.g., K2 removed AC when CD was indirectly connected, added DE when CD was disconnected, and added BC when CD was directly connected). No clear rule for K1 or K2 is established from this trajectory.  

**Alternative Explanations:**  
- The rule for K3 may depend on the presence of the BE track (toggle), but this is consistent with the observed steps.  
- Other buttons may involve context-dependent edits not captured here.  

**Trajectory Evidence:**  
- **H08 Steps 3 & 6** confirm the K3 rule for BE.  
- Other steps (1, 2, 4, 5) suggest K1/K2 edits are context-specific but lack a clear pattern.
