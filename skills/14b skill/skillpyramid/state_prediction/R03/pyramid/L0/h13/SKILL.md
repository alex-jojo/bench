---
name: state-prediction-r03-h13
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Button K1 (AB):**  
- **If relationship is direct** (AB exists), **remove AB**.  
  - Supported by Step 6: Pressing K1 while AB is direct removes it.  

**Button K3 (BE):**  
- **If relationship is direct** (BE exists), **remove BE**.  
  - Supported by Step 1: Pressing K3 while BE is direct removes it.  
- **If relationship is indirect** (B-E connected via other stations), **remove a track connected to B** (e.g., BC).  
  - Supported by Step 2: Pressing K3 while B-E are indirectly connected removes BC.  
- **If relationship is disconnected** (no path between B-E), **add a track connected to E** (e.g., DE).  
  - Supported by Step 4: Pressing K3 while B-E are disconnected adds DE.  

**Button K2 (CD):**  
- **If relationship is disconnected** (no CD or indirect path), **remove a track connected to D** (e.g., BD).  
  - Supported by Step 3: Pressing K2 while C-D are disconnected removes BD.  
- **If relationship is direct** (CD exists), **add AE** (unrelated to CD, but observed in Step 5).  
  - This action is **untested** and may be an outlier.  

**Unresolved Cases:**  
- K2's behavior when CD is direct (Step 5) adds AE, which is not directly tied to the inspection pair CD. This may indicate a secondary rule or noise.  
- No evidence for K2's behavior when the relationship is indirect (e.g., C-D connected via other stations).  

**Trajectory Evidence:**  
- H13 Steps 1–7 confirm K1 and K3 rules.  
- K2’s behavior is partially supported but ambiguous.  

**Conclusion:**  
Apply the tested rules for K1 and K3. For K2, prioritize removing tracks connected to D when disconnected, but treat direct CD actions as unverified.
