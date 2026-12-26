---
name: state-prediction-r11-h13
description: |
  **Skill:**
---

**Skill:**

- **K1 (AB):**  
  - *Direct:* Removes AB (e.g., H13 step 2: `AB` removed when A-B were directly connected).  
  - *Disconnected:* Removes CD (e.g., H13 step 3: `CD` removed when A-B had no path).  

- **K3 (BE):**  
  - *Indirect:* Removes a track on the B-E path (e.g., H13 step 1: `CE` removed when B-E were connected via B-A-C-E).  
  - *Disconnected:* Adds a track connecting E to another station (e.g., H13 step 4: `DE` added when B-E had no path).  

- **K2 (CD):**  
  - *Unresolved:* No consistent rule observed (e.g., H13 step 5: no change when C-D were indirectly connected via A-E-D).  

**Evidence:**  
- **H13** confirms K1 and K3 rules for specific relationships.  
- K2 remains untested in this trajectory.
