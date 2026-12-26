---
name: state-prediction-r09-h15
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Supported Rules:**

- **K1 (AB):**
  - If **AB is indirectly connected** (via other stations), **add the direct track AB**.  
    *Evidence:* Step 4 (before: AC, BC, BD; after: AB added).  
  - If **AB is disconnected**, **remove a track connected to A or B**.  
    *Evidence:* Step 2 (before: AE, BC, BD; after: AE removed).

- **K3 (BE):**
  - If **BE is indirectly connected** (via other stations), **remove a track from the indirect path**.  
    *Evidence:* Step 1 (before: AD, AE, BC, BD; after: AD removed, breaking the path B-D-A-E).

**Unresolved Cases:**
- **K2 (CD):** When **CD is indirectly connected** (via B), the action was to **add AC**, which connects C to A (not directly to D). This may indicate a pattern of adding tracks connected to one station in the inspection pair, but further data is needed to confirm.  
  *Observation:* Step 3 (before: BC, BD; after: AC added).

**Application Notes:**
- These rules apply only to the observed trajectory (H15).  
- **K1** consistently targets AB's connectivity state, while **K3** acts on indirect paths.  
- **K2** requires further testing to confirm if it adds tracks connected to one station in the inspection pair.  

**Caveats:**
- A single example cannot confirm "always" or "never" rules.  
- The removal of AE in Step 2 (K1) may also reflect an alternative strategy (e.g., prioritizing A over B).  
- The addition of AC in Step 3 (K2) may be an exception or part of a broader pattern.
