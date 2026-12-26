---
name: state-prediction-r10-h20
description: |
  Provisional Skill for Instance H20
---

### Provisional Skill for Instance H20

**Supported Rules:**
- **K2 (CD):**  
  - *If the relationship between C and D is **direct** (track CD exists), pressing K2 **removes CD**.*  
    - Observed in Step 1: Initial state has CD → removed after K2 press.  
  - *If the relationship between C and D is **indirect** (connected via other stations), pressing K2 **removes a track from the indirect path**.*  
    - Observed in Step 2: C and D are connected via A/E → removed DE (part of the indirect path C-E-D).  

- **K3 (BE):**  
  - *If the relationship between B and E is **indirect** (connected via C), pressing K3 **adds BE**.*  
    - Observed in Step 6: B and E are connected via C → BE added after K3 press.  

**Unresolved Cases:**  
- **K2 (CD):** When the relationship is **disconnected** (no path between C and D), pressing K2 **adds BC** (Step 4). This may indicate a rule to connect to one of the inspection pair's stations, but requires further evidence.  
- **K3 (BE):** When the relationship is **disconnected** (no path between B and E), pressing K3 **removes AD** (Step 3). This action is unrelated to BE and remains untested.  
- **K1 (AB):** When the relationship is **indirect** (connected via C), pressing K1 **adds BD** (Step 5). This may suggest adding a track adjacent to B, but lacks additional examples.  

**Conclusion:**  
The most consistent rules are for **K2 (direct → remove CD)** and **K3 (indirect → add BE)**. Other cases require further observation to confirm or refute.  

**Trajectory Evidence:**  
- H20 Steps 1, 2, 4, 6 support the above rules.  
- Step 3 (K3 removing AD) and Step 5 (K1 adding BD) remain unresolved.
