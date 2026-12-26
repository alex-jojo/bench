---
name: state-prediction-r03-h02
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Supported Rules:**
- **K3 (BE):** When the inspection pair **BE** is **direct** (track BE exists), pressing **K3** **removes** the **BE** track.  
  - *Evidence:* Trajectory H02, step 1: K3 removes BE from the initial map.  
- **K1 (AB):** When the inspection pair **AB** is **direct** (track AB exists), pressing **K1** **removes** a track connected to **A** or **B** (e.g., **AD** in step 2 of H02).  
  - *Evidence:* Trajectory H02, step 2: K1 removes **AD** (connected to A) after AB is direct.  
- **K2 (CD):** When the inspection pair **CD** is **indirect** (no direct CD track, but connected via other stations), pressing **K2** **removes** a track connected to **C** or **D** (e.g., **BD** in step 4 of H02).  
  - *Evidence:* Trajectory H02, step 4: K2 removes **BD** (connected to D) after CD is indirectly connected via B.  

**Applicability:**  
- These rules apply when the inspection pair’s relationship is **direct** (track exists) or **indirect** (connected via other stations).  
- **Unresolved Cases:**  
  - No evidence for **K2** when CD is **disconnected** (no indirect or direct connection).  
  - No evidence for **K1** when AB is **indirect** or **disconnected**.  

**Observations from H02:**  
- Pressing **K3** toggles BE’s presence (removes it when direct).  
- Pressing **K1** and **K2** removes tracks connected to their inspection pair’s stations, not the inspection pair’s track itself.  

**Limitations:**  
- This skill is derived from a single trajectory and may not generalize to all states.  
- The exact target track for removal (e.g., AD vs. BC) depends on the map’s current state and is not explicitly defined by the rules.
