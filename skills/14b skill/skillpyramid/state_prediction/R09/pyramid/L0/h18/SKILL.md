---
name: state-prediction-r09-h18
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observed Rules:**
- **K1 (AB):**  
  - If **A-B is direct** (track AB exists), **add DE**.  
  - (Evidence: Step 4 of H18, where AB was direct and DE was added.)
- **K2 (CD):**  
  - If **C-D is direct** (track CD exists), **remove CD**.  
  - If **C-D is disconnected**, **add BD**.  
  - (Evidence: Step 1 (removed CD) and Step 3 (added BD) of H18.)
- **K3 (BE):**  
  - If **B-E is disconnected**, **add BE**.  
  - If **B-E is direct** (track BE exists), **remove BC**.  
  - (Evidence: Step 2 (added BE) and Step 5 (removed BC) of H18.)

**Applicability:**  
These rules apply based on the pre-press relationship of the inspection pair (direct/indirect/disconnected). The edits target tracks not necessarily tied to the inspection pair but appear to aim at altering connectivity patterns.

**Unresolved Cases:**  
- The exact logic for selecting BD (K2) or BC (K3) is unclear; alternative edits (e.g., adding CE for K2) are not ruled out by this trajectory.  
- No evidence is provided for K2/K3 in other relationship states (e.g., indirect for K2).  

**Caveats:**  
A single trajectory cannot confirm these rules are universal. For example, K1's addition of DE may depend on other unobserved factors. Future steps should test these rules in varied states.  

**Trajectory Reference:**  
- H18: Steps 1–5 show consistent edits aligned with the above rules.
