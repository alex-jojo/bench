---
name: state-prediction-r08-h09
description: |
  Provisional Skill for Instance H09
---

### Provisional Skill for Instance H09

**Supported Rules:**
1. **K1 (AB) when relationship is disconnected (A-B not connected):**  
   - **Action:** Adds a track connecting to **E** (e.g., CE in step 2).  
   - **Observation:** Trajectory H09, step 2: Pressing K1 (AB) when disconnected added CE.  

2. **K2 (CD) when relationship is disconnected (C-D not connected):**  
   - **Action:** Adds a track connecting **D to E** (DE in step 3).  
   - **Observation:** Trajectory H09, step 3: Pressing K2 (CD) when disconnected added DE.  

3. **K1 (AB) when relationship is direct (A-B connected):**  
   - **Action:** Removes a track connected to **B** (e.g., BD in step 6).  
   - **Observation:** Trajectory H09, step 6: Pressing K1 (AB) when direct removed BD.  

4. **K3 (BE) when relationship is disconnected (B-E not connected):**  
   - **Action:** Removes a track not involving **B or E** (AD in step 1).  
   - **Observation:** Trajectory H09, step 1: Pressing K3 (BE) when disconnected removed AD.  

**Unresolved Cases:**
- **K3 (BE) when relationship is indirect (B-E connected via other stations):** No change (step 4).  
- **K2 (CD) when relationship is direct (C-D connected):** No change (step 5).  
- **K1 (AB) when relationship is direct (A-B connected):** Inconsistent behavior (step 6: removed BD; step 7: no change).  

**Conclusion:**  
The button actions for **K1** and **K2** align with adding tracks to connect to **E** or removing tracks adjacent to the inspection pair’s stations when the relationship is direct. **K3**’s behavior is less consistent, with one instance of removing a non-related track. Further evidence is needed to confirm rules for **K3** and resolve inconsistencies in **K1**’s direct relationship actions.  

**Cited Trajectories:**  
- H09: Steps 1, 2, 3, 6, 7.
