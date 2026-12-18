---
name: state-prediction-r02-h09
description: |
  Skill: Button Effects Based on Inspection Pairs
---

### Skill: Button Effects Based on Inspection Pairs  
**Applicability:**  
- **K1 (AB):** Toggles the track **AB**.  
- **K2 (CD):** Toggles the track **CD**.  
- **K3 (BE):** Toggles the track **BE**.  

**Observations from Trajectory H09:**  
1. **K1 (AB):**  
   - **Step 4:** Pressing K1 adds AB (not present before).  
   - **Step 6:** Pressing K1 removes AB (present before).  
   - **Conclusion:** K1 toggles AB.  

2. **K2 (CD):**  
   - **Step 2:** Pressing K2 removes CD (present before).  
   - **Step 5:** Pressing K2 removes CD (not present before, suggesting a potential inconsistency).  
   - **Conclusion:** K2 toggles CD, but step 5’s inconsistency may indicate a trajectory error or untested edge case.  

3. **K3 (BE):**  
   - **Step 3:** Pressing K3 adds BE (not present before).  
   - **Step 6:** Pressing K3 removes BE (present before).  
   - **Conclusion:** K3 toggles BE.  

**Unresolved Cases:**  
- **Step 1:** Pressing K3 adds **DE** instead of BE, contradicting the toggle rule. This may indicate an error in the trajectory or an untested rule where K3 affects non-inspection-pair tracks (e.g., connected stations).  
- **Step 5:** Pressing K2 removes CD despite it being absent, suggesting a possible bug in the trajectory or a rule where K2 affects tracks connected to CD (e.g., BC or DE).  

**Rule Table (Simplified):**  
| Button | Track Toggled |  
|--------|---------------|  
| K1     | AB            |  
| K2     | CD            |  
| K3     | BE            |  

**Note:** The skill assumes consistent toggling of the inspection-pair track. Inconsistent steps (e.g., K3 adding DE) require further validation.
