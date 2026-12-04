---
name: state-prediction-r07-h20
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Supported Rules:**
- **K2 (CD):**  
  - *If the pair CD is directly connected (track CD exists), pressing K2 removes CD.*  
    - Observed in **step 2**: CD was present, and pressing K2 removed it.  
  - *If CD is not present but C and D are indirectly connected (via other stations), pressing K2 may remove a different track (e.g., AD).*  
    - Observed in **step 4**: CD was absent, but C and D were indirectly connected (via E). Pressing K2 removed AD instead.  

- **K3 (BE):**  
  - *If BE is disconnected (no direct or indirect route), pressing K3 adds a direct track BE.*  
    - Observed in **step 3**: BE was disconnected initially, and pressing K3 added BE.  

**Unresolved Cases:**  
- **K1 (AB):**  
  - *When AB is directly connected (track AB exists), pressing K1 added CE (a track unrelated to AB).*  
    - Observed in **step 1**: AB was direct, and pressing K1 added CE. This effect is untested in other contexts and may not generalize.  

**Limitations:**  
- The effect of **K1** in step 1 appears arbitrary and may depend on other factors not captured in the trajectory.  
- **K2**'s behavior when CD is absent (but C and D are indirectly connected) is inconsistent with its direct-removal rule.  

**Applicability:**  
- Rules for **K2** and **K3** are supported by evidence in the trajectory.  
- **K1** requires further testing to confirm its general behavior.  

**Trajectory Evidence:**  
- **H20** steps 2, 3, and 4 confirm K2 and K3 rules.  
- Step 1 suggests K1 adds CE when AB is direct, but this remains untested in other states.
