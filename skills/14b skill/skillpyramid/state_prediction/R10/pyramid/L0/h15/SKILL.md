---
name: state-prediction-r10-h15
description: |
  Provisional Skill for Instance H15
---

### Provisional Skill for Instance H15

**Supported Rules:**
- **K2 (CD):** When the inspection pair **CD** is **direct** (track CD exists), the button **removes CD**.  
  - *Evidence:* Step 3 (H15): `["CD"]` → `["AC","BD","BE","DE"]` after removing CD.  
- **K2 (CD):** When the inspection pair **CD** is **disconnected** (track CD does not exist), the button **removes DE**.  
  - *Evidence:* Step 5 (H15): `["DE"]` → `["AB","AC","BD","BE"]` after removing DE.  

**Unresolved Cases:**
- **K1 (AB):** When the inspection pair **AB** is **disconnected**, the button **sometimes adds AB** (step 4) and **sometimes adds BD** (step 2). This inconsistency suggests the rule depends on additional, unobserved factors.  
  - *Step 2:* `["AC","BE","CD","DE"]` (AB disconnected) → added BD.  
  - *Step 4:* `["AC","BD","BE","DE"]` (AB disconnected) → added AB.  
- **K3 (BE):** When the inspection pair **BE** is **direct** (track BE exists), the button **adds AC** (step 1). This is an isolated case and requires further validation.  

**Conclusion:**  
The only confirmed rule is for **K2 (CD)**: it removes the inspection pair's track when direct and removes DE when disconnected. For **K1 (AB)** and **K3 (BE)**, the effects are inconsistent or untested, requiring more data to generalize.  

---  
*Trajectory IDs cited: H15 (steps 3, 4, 5).*
