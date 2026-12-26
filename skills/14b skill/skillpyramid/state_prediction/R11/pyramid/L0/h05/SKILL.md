---
name: state-prediction-r11-h05
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Supported Rules:**
- **K1 (AB):** When the relationship between A and B is *direct* (track AB exists), pressing K1 **removes AB**.  
  *Evidence:* Trajectory H05, step 1: AB is removed after pressing K1 when the initial map had AB.  

- **K3 (BE):** When the relationship between B and E is *disconnected* (no direct or indirect path), pressing K3 **toggles a track connected to E** (e.g., removes CE if present, adds AE if absent).  
  *Evidence:*  
  - Step 2: CE is removed after pressing K3 when BE was disconnected.  
  - Step 4: AE is added after pressing K3 when BE remained disconnected.  

- **K2 (CD):** When the relationship between C and D is *direct* (track CD exists), pressing K2 **removes a track connected to D** (e.g., AD).  
  *Evidence:* Trajectory H05, step 3: AD is removed after pressing K2 when CD was present.  

**Unresolved Cases:**
- The rule for **K2** is untested beyond this trajectory. It is unclear whether removing AD is a general pattern or specific to the initial state.  
- **K3** toggles tracks connected to E, but it is not confirmed whether this applies to all tracks connected to E or only specific ones (e.g., CE/AE in this case).  

**Applicability:**  
- These rules apply to the observed trajectory but require further testing to confirm consistency across different states.  
- The same button may affect different tracks depending on the current map state, as seen with K3 (CE → AE).  

**Citations:**  
- Trajectory H05: Steps 1–4 show the effects of K1, K2, and K3 under varying relationships.  
- Terminal reward = 0: The goal (adding BE) was not achieved within the budget, suggesting the rules for K3 may not reliably add BE directly.
