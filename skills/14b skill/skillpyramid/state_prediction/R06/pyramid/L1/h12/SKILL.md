---
name: state-prediction-r06-h12
description: |
  Provisional Skill for Instance H12
---

### Provisional Skill for Instance H12

**Rule:**  
- **K1 (AB):** Toggles the AB track (adds if absent, removes if present).  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** [reuse skill: button-toggle-be-track | when: K3 pressed | provides: BE track toggle]

**Evidence:**  
- **Step 2 (K3):** BE is present before the press; after pressing K3, BE is removed.  
- **Step 4 (K1):** AB is absent before the press; after pressing K1, AB is added.  
- **Step 5 (K1):** AB is present before the press; after pressing K1, AB is removed.  

**Unresolved Case:**  
- **Step 1 (K1):** The inspection pair AB is **indirect** (connected via E), yet pressing K1 adds CD (K2's pair). This contradicts the observed pattern and suggests either an error in the data or an untested interaction where the button affects a non-assigned pair.  

**Conclusion:**  
The skill aligns with toggling the inspection pair's track, but **Step 1** remains unexplained. The K3 behavior is now delegated to `button-toggle-be-track`, which reliably toggles BE. Future tests should verify whether K1 can affect non-assigned pairs under specific conditions.
