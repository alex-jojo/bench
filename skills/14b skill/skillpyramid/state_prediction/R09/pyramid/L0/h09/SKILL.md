---
name: state-prediction-r09-h09
description: |
  Skill for Trajectory H09
---

### Skill for Trajectory H09

**Supported Rules:**
- **K3 toggles the BE track**:  
  - Pressing **K3** (BE) **adds** BE if absent (e.g., step 2: `["BC", "DE"]` → `["BC", "BE", "DE"]`) and **removes** BE if present (e.g., step 4: `["AC", "BC", "BE", "DE"]` → `["AC", "BE", "DE"]`).  
- **K2 adds a track between B and D when BE is present**:  
  - In step 5, pressing **K2** (CD) adds **BD** after BE was present (`["AC", "BE", "DE"]` → `["AC", "BD", "BE", "DE"]`).  
  - Earlier, pressing **K2** (CD) added **AC** in step 3 (`["BC", "BE", "DE"]` → `["AC", "BC", "BE", "DE"]`), but this may be an untested possibility (no evidence rules it out).  

**Unresolved Cases:**  
- **K1's effect** (AB): Pressing **K1** in step 1 removed **AE** from the map (`["AE", "BC", "DE"]` → `["BC", "DE"]`). This contradicts the inspection pair AB, suggesting an untested rule (e.g., K1 removes AE if AE exists). No other evidence confirms this behavior.  

**Applicability:**  
- The skill applies to the trajectory’s observed steps but cannot generalize K1’s behavior without further data.  

**Citations:**  
- K3 toggles BE: Steps 2 and 4.  
- K2 adds BD (step 5), AC (step 3).  
- K1 removes AE: Step 1.
