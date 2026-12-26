---
name: state-prediction-r11-h18
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observed Rules:**
- **K2 (CD):**  
  - *If the relationship between C and D is **direct** (track CD exists), remove a track connected to D (e.g., AD).*  
  - *If the relationship is **disconnected** (no track CD or path), add a track connected to D (e.g., DE).*  
  - *Evidence:* Trajectory H18 steps 2 and 4.  

- **K3 (BE):**  
  - *If the relationship between B and E is **indirect** (no direct track BE, but a path exists), remove a track connected to E (e.g., CE).*  
  - *Evidence:* Trajectory H18 step 1.  

**Unresolved Cases:**  
- **K1 (AB):** No consistent rule inferred from the single observation (removed CD, which is not connected to A or B). Additional data required to confirm behavior.  

**Application:**  
Use the above rules for K2 and K3. For K1, avoid assumptions until further evidence is available.  

**Cited Trajectory:** H18 (steps 1–4).
