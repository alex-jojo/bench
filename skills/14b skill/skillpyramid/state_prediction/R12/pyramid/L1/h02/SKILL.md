---
name: state-prediction-r12-h02
description: |
  Skill: Button Press Effects on Track Map with CD Toggle Delegation
---

### Skill: Button Press Effects on Track Map with CD Toggle Delegation

**Supported Rules:**
- **K1 (AB):** Pressing K1 **removes the AB track** if it is present.  
  *Observed in step 3 of trajectory H02*: Before state had AB, after pressing K1, AB was removed.  

- **K2 (CD):** Pressing K2 **delegates to the CD track toggle operation**  
  *Observed in steps 2 and 4 of H02*:  
  - Step 2: CD was absent before, added after pressing K2.  
  - Step 4: CD was absent before, added after pressing K2.  

  [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button pressed | provides: toggle CD track based on pre-press relationship]

**Unresolved Cases:**
- **K3 (BE):** Pressing K3 **adds a new track**, but the specific track varies depending on the current state.  
  *Observed in steps 1 and 5 of H02*:  
  - Step 1: AD was added (not part of BE pair).  
  - Step 5: BD was added (not part of BE pair).  
  *This contradicts the problem’s assertion that the same button and relationship always select the same edit. The exact mechanism for K3 remains untested and unresolved.*  

**Applicability:**  
- K1 and K2 effects are confirmed by direct observations in H02.  
- K3’s behavior is inconsistent with the problem’s constraints and requires further testing to determine its rule.  

**Unresolved Possibility:**  
- K3 may add tracks connected to stations in its pair (BE), but the specific track (e.g., AD, BD) depends on other factors not yet identified.
