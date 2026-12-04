---
name: state-prediction-r02-h04
description: |
  Skill: Toggle Inspection Pair Track
---

### Skill: Toggle Inspection Pair Track

**Supported Rules:**
- **K1 (AB)** toggles the presence of track **AB**.  
  - Evidence: In step 5, pressing K1 adds AB (initial state: no AB → after: AB present). In step 7, pressing K1 removes AB (initial state: AB present → after: AB removed).  
- **K2 (CD)** toggles the presence of track **CD**.  
  - Evidence: In step 1, pressing K2 removes CD (initial state: CD present → after: CD removed). In step 8, pressing K2 adds CD (initial state: CD absent → after: CD present).  
- **K3 (BE)** toggles the presence of track **BE**.  
  - Evidence: In step 4, pressing K3 adds BE (initial state: BE absent → after: BE present). In step 6, pressing K3 removes BE (initial state: BE present → after: BE removed).  

**Applicability:**  
Each button press modifies the track between its assigned inspection pair (AB, CD, BE) by toggling its presence. This rule holds in steps 1, 4–6, and 8.  

**Unresolved Cases:**  
- **Step 2 (K1 pressed):** The inspection pair AB is not modified (no AB added), but **CE** is removed. This contradicts the toggle rule and may indicate an alternative mechanism or data inconsistency.  
- **Step 3 (K2 pressed):** The inspection pair CD is not modified (no CD added), but **BC** is added. This violates the toggle rule and remains unexplained.  
- **Step 7 (K1 pressed):** The inspection pair AB is not removed (AB remains present), but **CD** is added. This also contradicts the toggle rule.  

**Conclusion:**  
The button presses consistently toggle the track between their assigned inspection pair stations in most observed cases. However, some steps (2, 3, 7) show deviations, suggesting either untested possibilities or errors in the trajectory data. Further evidence is needed to resolve these conflicts.  

**Trajectory IDs Referenced:** H04 (steps 1, 4–8).
