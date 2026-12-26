---
name: state-prediction-r04-h09
description: |
  **Skill:**
---

**Skill:**  
For button **K3** (inspection pair BE):  
- If BE is **direct** (track present), pressing K3 **removes BE** (observed in H09 step 1).  
- If BE is **indirect** (connected via other stations), pressing K3 **adds AC** (H09 step 2).  
- If BE is **disconnected**, pressing K3 **adds DE** (H09 step 5).  

For button **K2** (inspection pair CD):  
- If CD is **indirect** (connected via A), pressing K2 **removes BD** (H09 step 3).  

For button **K1** (inspection pair AB):  
- If AB is **disconnected**, pressing K1 **removes AD** (H09 step 4).  

**Notes:**  
- These rules are derived from the H09 trajectory and apply to the observed relationships.  
- Unresolved cases: The effect of K3 on BE when indirect or disconnected may vary in other contexts (e.g., different track configurations).  
- Other buttons (K1, K2) have limited evidence (single step each) and require further testing.
