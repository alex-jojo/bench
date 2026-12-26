---
name: state-prediction-r03-h14
description: |
  Skill: Button Press Effects on Track Connections
---

### Skill: Button Press Effects on Track Connections

**Observed Rules:**
- **K1 (AB):** When AB is *direct* (track exists), pressing K1 removes a track connected to **A** or **B**.  
  - *Example:* In trajectory H14, K1 removed **AD** (connected to A) from the initial map where AB was direct.  
- **K3 (BE):** Regardless of whether BE is *direct* or *disconnected*, pressing K3 removes a track connected to **B** or **E**.  
  - *Examples:*  
    - K3 removed **BC** (connected to B) when BE was direct (step 2).  
    - K3 removed **BC** (connected to B) again when BE was disconnected (step 3).  

**Unresolved Cases:**
- **K2 (CD):** The only observed action (step 4) added **AE** when CD was direct. This does not align with the pattern of removing tracks connected to C or D. This may indicate an untested rule or an exception.  

**Applicability:**  
- The rules for K1 and K3 are supported by the trajectory.  
- K2’s effect remains uncertain based on the provided evidence.  

**Trajectory Evidence:**  
- H14: K1 (direct AB) → removed AD (connected to A).  
- H14: K3 (direct BE) → removed BC (connected to B).  
- H14: K3 (disconnected BE) → removed BC (connected to B).  
- H14: K2 (direct CD) → added AE (no clear connection to C/D).  

**Conclusion:**  
Pressing K1 or K3 removes a track connected to the inspection pair’s stations (A/B for K1, B/E for K3). K2’s behavior requires further testing.
