---
name: state-prediction-r06-h13
description: |
  Skill for Trajectory H13
---

### Skill for Trajectory H13

**Supported Rules:**
- **K1 (AB):** Toggles the track between A and B.  
  - *Evidence:* In step 2, pressing K1 added AB (initially absent) to the map.  
- **K3 (BE):** [reuse skill: button-toggle-be-track | when: K3 pressed | provides: toggle BE track]
- **K2 (CD):** Toggles a track connected to either **C** or **D**, depending on the map state.  
  - *Evidence:*  
    - Step 1: Pressing K2 removed **AC** (connected to C).  
    - Step 4: Pressing K2 added **DE** (connected to D).  
  - *Unresolved:* The exact mechanism for selecting which track to toggle (e.g., AC vs. DE) is unclear.  

**Applicability:**  
- K1 and K3 follow a direct toggle pattern aligned with their inspection pairs.  
- K2's behavior is context-dependent, toggling tracks connected to **C** or **D** but not strictly the inspection pair **CD**.  

**Unresolved Cases:**  
- Why K2 toggles **AC** (C-connected) in step 1 but **DE** (D-connected) in step 4.  
- No evidence rules out other possibilities (e.g., toggling **CD** itself in other contexts).  

**Trajectory ID:** H13  
**Observations:** K1 and K3 follow expected toggle rules; K2’s effect depends on map state but consistently affects tracks connected to C or D.
