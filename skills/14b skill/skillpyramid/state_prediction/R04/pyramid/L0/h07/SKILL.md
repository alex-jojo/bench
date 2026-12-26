---
name: state-prediction-r04-h07
description: |
  Provisional Skill for Instance H07
---

### Provisional Skill for Instance H07

**Rules Identified:**

1. **K2 (CD):**  
   - **If CD is disconnected** (no route between C and D), **add CD**.  
     - *Evidence*: Step 3: CD was added when C and D were disconnected.  
   - **If CD is indirectly connected** (a path exists, e.g., via E-B-D), **remove a track from the path**.  
     - *Evidence*: Step 1: BD was removed from the path C-E-B-D.  
   - **Unresolved**: When CD is directly connected (CD exists), the action (e.g., removing AB in Step 5) is inconsistent and untested.  

2. **K3 (BE):**  
   - **If BE is directly connected** (BE exists), **remove BE**.  
     - *Evidence*: Step 2: BE was removed when directly connected.  
   - **If BE is disconnected** (no route between B and E), **add a track** (specific target unclear).  
     - *Evidence*: Step 6: DE was added when BE was disconnected. Step 4: AC was added, but its relevance to BE is unresolved.  
   - **Unresolved**: The target track added when BE is disconnected (e.g., DE vs. AC) is not consistently determined.  

**Untested Possibilities:**  
- K2's action when CD is directly connected (Step 5) may not follow the indirect/disconnected rules.  
- K3's added track when BE is disconnected (e.g., AC in Step 4) may depend on other factors not captured by the inspection pair.  

**Conclusion:**  
Pressing **K2** adds CD when disconnected or removes a path track when indirectly connected. Pressing **K3** removes BE when directly connected or adds a track when disconnected (target uncertain). Unresolved cases require further evidence.  

**Trajectory Reference:**  
- *H07 Steps 1–3, 6* confirm the rules for K2 and K3 in direct/disconnected states.  
- *H07 Steps 4, 5* highlight unresolved behavior in indirect and direct states.
