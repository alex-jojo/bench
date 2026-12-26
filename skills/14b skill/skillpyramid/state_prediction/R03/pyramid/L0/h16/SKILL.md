---
name: state-prediction-r03-h16
description: |
  **Skill:**
---

**Skill:**  
- **K1 (AB):**  
  - *If A and B are indirectly connected* (e.g., via D), **remove BE** (observed in H16-step1).  
  - *If A and B are disconnected*, **add AC** (observed in H16-step4).  
  - *Unresolved:* Effect when A and B are directly connected (no data).  

- **K3 (BE):**  
  - *If B and E are indirectly connected* (e.g., via D), **remove BC** (observed in H16-step2).  
  - *Unresolved:* Effects for direct or disconnected relationships (no data).  

- **K2 (CD):**  
  - *If C and D are disconnected*, **remove BD** (observed in H16-step3).  
  - *If C and D are indirectly connected* (e.g., via A), **add CD** (observed in H16-step5).  
  - *If C and D are directly connected*, **add AE** (observed in H16-step6).  

**Notes:**  
- Rules are provisional and derived from H16’s steps.  
- Conflicts or untested scenarios (e.g., K1 with direct AB relationship) remain unresolved.  
- The same action (e.g., K2) can target different tracks depending on the pre-press relationship.
