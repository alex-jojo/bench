---
name: state-prediction-r12-h14
description: |
  Provisional Skill for Button Actions with CD Toggle Reuse
---

### Provisional Skill for Button Actions with CD Toggle Reuse

**Supported Rules:**
- **K1 (AB):**  
  - *When the relationship between A and B is disconnected (no direct track):* Pressing K1 adds the **AB** track.  
  - *When the relationship is direct (AB is present):* Pressing K1 removes the **AB** track.  
  - *Evidence:*  
    - Trajectory H14, step 2: Added AB (disconnected → direct).  
    - Trajectory H14, step 5: Removed AB (direct → disconnected).  

- **K2 (CD):**  
  - [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button pressed | provides: Toggle CD track presence based on pre-press relationship state]  

**Unresolved Cases (K3 - BE):**  
- *When the relationship between B and E is direct (BE present):*  
  - Pressing K3 **may** remove BE and add an unrelated track (e.g., AD or BD) in some cases.  
  - *Observations:*  
    - Trajectory H14, step 1: Pressing K3 added **AD** (BE present).  
    - Trajectory H14, step 6: Pressing K3 removed **BE** and added **BD** (BE present).  
  - *No consistent rule established* due to conflicting outcomes.  

**Untested Possibilities:**  
- Whether K3 toggles BE (like K1/K2) when BE is disconnected.  
- Whether K3 adds/removes tracks between other pairs (e.g., BD, AD) based on station relationships.  

**Conclusion:**  
- K1 follows a clear toggle pattern based on the directness of its assigned pair.  
- K2's behavior is now encapsulated in the reusable `toggle-cd-track-based-on-relationship` skill.  
- K3’s behavior remains inconsistent and requires further data to determine a rule.
