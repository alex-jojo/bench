---
name: state-prediction-r04-h20
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Supported Rules:**

1. **K2 (CD):**  
   - **If the relationship between C and D is direct**, the button removes the track **CD**.  
   - *Evidence:* Step 5 of trajectory H20: CD was present (direct), and pressing K2 removed it.  

2. **K3 (BE):**  
   - **If the relationship between B and E is direct**, the button removes the track **BE**.  
   - *Evidence:* Step 3 of trajectory H20: BE was present (direct), and pressing K3 removed it.  

3. **K1 (AB):**  
   - **If the relationship between A and B is indirect**, the button adds the track **AB**.  
   - *Evidence:* Step 1 of trajectory H20: A and B were connected via D and C (indirect), and pressing K1 added AB.  

**Unresolved Cases:**  
- **K1 (AB) when relationship is direct or disconnected:**  
  - *Step 2:* Pressing K1 (AB) when A and B were directly connected added **CE** instead of removing AB.  
  - *Step 6:* Pressing K1 (AB) when A and B were disconnected removed AB (which was not present).  
  - *Conclusion:* These cases are inconsistent or untested. No rule can be confidently inferred for K1 in these scenarios.  

**Application:**  
- For K2 and K3, the rule is clear: **remove the inspection pair’s track** when the relationship is direct.  
- For K1, only the **indirect** case is confirmed. Other cases require further evidence.  

**Caveat:**  
- The trajectory includes steps where the button’s effect does not align with the inspection pair (e.g., K1 adding CE in Step 2). This suggests the edit may target **any track**, not just the inspection pair’s track. However, no pattern for such cases is evident from the data.
