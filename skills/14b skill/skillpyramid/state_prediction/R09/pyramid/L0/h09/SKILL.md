---
name: state-prediction-r09-h09
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Supported Rules:**

- **K3 (BE):**  
  - If the relationship between **B and E** is **direct** (a direct track exists), pressing **K3** removes the **BE** track.  
  - If the relationship is **disconnected**, pressing **K3** adds the **BE** track.  
  - *Evidence:*  
    - Step 2: Disconnected → added BE.  
    - Step 4: Direct (BE present) → removed BE.  

- **K1 (AB):**  
  - If the relationship between **A and B** is **disconnected**, pressing **K1** removes a track connected to **A** (e.g., **AE**).  
  - *Evidence:* Step 1: Disconnected → removed **AE** (A’s track).  
  - *Unresolved:* Unclear if tracks connected to **B** (e.g., **BC**) are targeted in other scenarios.  

- **K2 (CD):**  
  - If the relationship between **C and D** is **disconnected**, pressing **K2** adds a track connecting **C** or **D** to another station.  
  - *Evidence:*  
    - Step 3: Disconnected → added **AC** (connects **C** to **A**).  
    - Step 5: Disconnected → added **BD** (connects **D** to **B**).  
  - *Unresolved:* The choice of which station (C or D) to connect depends on the map state and is not consistently determined by the data.  

**Untested Possibilities:**  
- Whether **K1** removes tracks connected to **B** (e.g., **BC**) in other scenarios.  
- Whether **K2** adds tracks that do not directly involve **C** or **D** (e.g., **AB**).  

**Conclusion:**  
The skill is to toggle **BE** (K3) based on the **B-E** relationship, remove **A-connected** tracks (K1) when **A-B** is disconnected, and add **C/D-connected** tracks (K2) when **C-D** is disconnected. However, the exact target tracks for **K1** and **K2** are context-dependent and require further data to generalize.  

*Trajectory H09 supports these rules but does not rule out alternative interpretations for K1 and K2.*
