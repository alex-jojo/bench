---
name: state-prediction-r09-h06
description: |
  Provisional Skill for Instance H06
---

### Provisional Skill for Instance H06

**Observed Rules:**
- **K2 (CD):**  
  - **Effect:** Removes the **CD** track if present.  
  - **Evidence:** In step 1, pressing K2 removed CD from the map (initial: `CD` present → after: `CD` absent).  

- **K3 (BE):**  
  - **Disconnection Case:** When BE is **disconnected** (no route between B and E), pressing K3 **adds the BE track**.  
    - **Evidence:** Step 3: Before state had no BE track (disconnected), and pressing K3 added `BE`.  
  - **Indirect Connection Case:** When BE is **indirectly connected** (e.g., via A-D), pressing K3 **removes a track from the indirect path** (e.g., AD).  
    - **Evidence:** Step 2: Before state had indirect B-E path (B-A-D-E), and pressing K3 removed `AD`.  

**Unresolved Cases:**
- **K3 (BE) when direct:**  
  - When BE is **directly connected** (e.g., `BE` present), the effect of pressing K3 is **unclear**.  
    - **Observation:** Step 4 shows pressing K3 removed `BC` (not directly related to BE), but this may reflect an untested or inconsistent behavior.  

**Conclusion:**  
Pressing **K2** reliably removes **CD**. Pressing **K3** adds **BE** when disconnected and removes a track from the indirect path (e.g., AD) when BE is indirectly connected. The effect of K3 when BE is directly connected remains untested in this trajectory.  

**Trajectory Cited:** H06 (steps 1–4).
