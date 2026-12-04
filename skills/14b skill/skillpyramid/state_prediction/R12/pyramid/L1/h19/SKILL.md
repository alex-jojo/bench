---
name: state-prediction-r12-h19
description: |
  Skill: Button Press Effects on Track Map
---

### Skill: Button Press Effects on Track Map

**Supported Rules:**
- **K1 (AB):** Toggles the track between **A and B**.  
  - *Observation H19-1:* Pressing K1 when AB is absent adds it.  
  - *Observation H19-3:* Pressing K1 when AB is present removes it.  
- **K2 (CD):** [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: Toggle CD track based on pre-press relationship state]
  - *Observation H19-6:* Pressing K2 when CD is absent adds it.  
  - *Observation H19-8:* Pressing K2 when CD is present removes it.  
- **K3 (BE):** Effect is **inconsistent** in the given data.  
  - *Observation H19-2:* Pressing K3 when BE is present adds **AD** (unrelated to BE).  
  - *Observation H19-5:* Pressing K3 when BE is absent adds **BD** (connected to B).  
  - *Observation H19-7:* Pressing K3 when BE is absent removes **CE** (connected to E).  

**Applicability:**  
- K1 reliably toggles AB.  
- K2 delegates CD toggling to the `toggle-cd-track-based-on-relationship` skill.  
- K3's effect remains **unresolved** due to conflicting outcomes.  

**Unresolved Cases:**  
- K3's action does not consistently affect the **BE** track (its assigned pair) or follow a predictable pattern.  

**Evidence:**  
- *H19-1, H19-3:* Confirm K1 toggles AB.  
- *H19-6, H19-8:* Confirm K2 toggles CD via the shared skill.  
- *H19-2, H19-5, H19-7:* Show inconsistent K3 behavior.  

**Conclusion:**  
Use K1 to toggle AB and K2 to toggle CD via the `toggle-cd-track-based-on-relationship` skill. K3's effect remains untested in a consistent manner and requires further observation.
