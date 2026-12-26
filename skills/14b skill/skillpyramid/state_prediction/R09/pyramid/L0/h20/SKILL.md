---
name: state-prediction-r09-h20
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observed Rules:**
1. **K3 (BE):**  
   - If **BE is directly connected** (present), pressing K3 **removes BE**.  
   - If **BE is disconnected**, pressing K3 **adds BE**.  
   *Evidence:*  
   - Step 3 (BE disconnected → added).  
   - Step 6 (BE present → removed).  

2. **K1 (AB):**  
   - If **AB is disconnected**, pressing K1 **adds AB**.  
   *Evidence:* Step 5 (AB disconnected → added).  
   - If **AB is connected** (directly or indirectly), pressing K1 may **add a different track** (e.g., DE in step 7). This effect is untested and speculative.  

3. **K2 (CD):**  
   - If **CD is directly connected**, pressing K2 **removes CD**.  
   *Evidence:* Step 1 (CD present → removed).  
   - If **CD is disconnected**, pressing K2 **adds a track connected to C or D** (e.g., BD in step 2, AC in step 4). This is inconsistent and not fully explained by the data.  

**Unresolved Cases:**  
- K2's behavior when CD is disconnected (e.g., adding BD vs. AC) lacks a clear pattern.  
- K1's effect when AB is connected (step 7) is untested and ambiguous.  

**Skill Summary:**  
- **K3** toggles BE’s presence based on its direct connectivity.  
- **K1** adds AB when AB is disconnected.  
- **K2** removes CD when it exists but adds unspecified tracks when CD is disconnected.  

**Trajectory ID:** H20  
**Observations:** K3’s behavior is fully explained; K1 and K2 require further testing to confirm rules.
