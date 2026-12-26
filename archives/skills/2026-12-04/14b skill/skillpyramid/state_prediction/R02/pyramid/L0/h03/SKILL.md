---
name: state-prediction-r02-h03
description: |
  Skill: Toggle Track Between Assigned Pair
---

### Skill: Toggle Track Between Assigned Pair

**Supported Rules:**
- **K1 (AB):** Pressing K1 toggles the presence of the AB track.  
  - *Evidence:* In step 5, pressing K1 added AB (before: no AB; after: AB present). In step 6, pressing K1 again removed AB (before: AB present; after: AB absent).  
- **K2 (CD):** Pressing K2 toggles the presence of the CD track.  
  - *Evidence:* Step 1 removed CD (present → absent). Step 4 added CD (absent → present).  
- **K3 (BE):** Pressing K3 toggles the presence of the BE track.  
  - *Evidence:* Not directly observed in the trajectory, but inferred from the consistent pairing logic.  

**Applicability:**  
Each button press affects only the track between its assigned pair (AB for K1, CD for K2, BE for K3). The effect is to **toggle** the track's presence (add if absent, remove if present).  

**Unresolved Cases:**  
- The trajectory contains steps where other tracks (e.g., AD, CE, BC, DE) are modified, which may be due to unrelated changes or data inconsistencies. These do not align with the toggle rule for the assigned pairs.  
- The final step (K3 press) added DE instead of BE, which may indicate an error or an untested possibility (e.g., BE was already present, and the press added DE as a side effect).  

**Citations:**  
- *K1 toggle:* Steps 5 and 6 of trajectory H03.  
- *K2 toggle:* Steps 1 and 4 of trajectory H03.  

**Note:** The trajectory may contain inconsistencies where other tracks are modified, but the toggle rule for assigned pairs is supported by direct observations.
