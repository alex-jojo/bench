---
name: state-prediction-r12-h04
description: |
  Provisional Skill for Button Actions with CD Toggle Reuse
---

### Provisional Skill for Button Actions

**Rules Inferred from Trajectory H04:**

- **K1 (AB):**  
  - If the relationship between **A and B** is **disconnected**, **add AE** (observed in step H04-1).  
  - If the relationship between **A and B** is **indirect** (connected via E), **add AB** (observed in step H04-6).  

- **K2 (CD):**  
  [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track based on C-D relationship]

- **K3 (BE):**  
  - If the relationship between **B and E** is **disconnected**, **add BD** (observed in step H04-2).  
  - If the relationship between **B and E** is **indirect** (connected via D), **remove a track connected to E** (e.g., CE in step H04-5).  

**Unresolved Cases:**  
- For **K3**, the action of removing a track connected to E (e.g., CE) when the relationship is indirect is supported by one observation but lacks consistency (no other steps confirm this pattern).  
- The choice of target tracks (e.g., AE for K1, BD for K3) is not fully explained by the inspection pair and may depend on other contextual factors.  

**Applicability:**  
- Rules for **K1** and **K2** are strongly supported by the trajectory.  
- **K3** requires further data to confirm its behavior in different states.  

**Citations:**  
- **K1:** Steps H04-1 (disconnected → AE added), H04-6 (indirect → AB added).  
- **K2:** Steps H04-3 (direct → CD removed), H04-7 (disconnected → CD added).  
- **K3:** Steps H04-2 (disconnected → BD added), H04-5 (indirect → CE removed).
