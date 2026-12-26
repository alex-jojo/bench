---
name: state-prediction-r05-h02
description: |
  Provisional Skill: K3 Button Behavior
---

### Provisional Skill: K3 Button Behavior

**Observed Rule:**  
When the inspection pair **BE** is:  
- **Disconnected**: Pressing **K3** adds a track connecting **E** to the network (e.g., **CE**).  
- **Indirect**: Pressing **K3** adds the direct track **BE**.  
- **Direct**: Pressing **K3** removes a track connected to **B** (e.g., **BD**).  

**Evidence from Trajectory H02:**  
1. **Step 1**: BE was disconnected (no path between B and E). K3 added **CE** (connecting E to C/D).  
2. **Step 2**: BE was indirectly connected (via C/D). K3 added **BE** (direct connection).  
3. **Step 3**: BE was directly connected. K3 removed **BD** (a track connected to B).  

**Unresolved Cases:**  
- The exact target track (e.g., CE vs. another track) when BE is disconnected is not universally determined by this example.  
- Other tracks connected to B (e.g., BD, BE) might be removed when BE is direct, but this is not tested beyond BD in the given data.  

**Applicability:**  
This rule applies to the **K3** button in this instance. Other buttons (K1, K2) require separate analysis.  

**Citations:**  
- Trajectory H02, Steps 1–3 (K3 actions).
