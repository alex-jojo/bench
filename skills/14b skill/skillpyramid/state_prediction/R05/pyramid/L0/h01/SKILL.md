---
name: state-prediction-r05-h01
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Supported Rules:**

1. **K1 (AB):**
   - **When the relationship between A and B is indirect (connected via other stations):**  
     Pressing K1 removes a track connected to A or B (e.g., AC in step 2 of trajectory H01).  
   - **When the relationship between A and B is direct (AB is present):**  
     Pressing K1 adds a track not directly related to AB (e.g., DE in step 5 of H01).  
   - *Unclear whether this behavior is consistent or if other tracks may be affected.*

2. **K2 (CD):**
   - **When the relationship between C and D is direct (CD is present):**  
     Pressing K2 removes CD (step 1 of H01).  
   - **When the relationship between C and D is disconnected:**  
     Pressing K2 may remove a different track (e.g., AE in step 3 of H01), but this is not fully explained by the inspection pair CD.  
   - *Ambiguity in target track selection when the relationship is disconnected.*

3. **K3 (BE):**
   - **When the relationship between B and E is disconnected:**  
     Pressing K3 adds a track connected to E (e.g., CE in step 4 of H01).  
   - *No evidence of removal behavior for K3 in this trajectory.*

**Unresolved Cases:**
- The exact rule for K2 when the relationship is disconnected (e.g., step 3 of H01) is unclear, as the target track (AE) is unrelated to the inspection pair CD.
- K1's behavior when the relationship is direct (e.g., step 5 of H01) adds a track (DE) not connected to the inspection pair AB, suggesting a rule that may depend on other factors not explicitly tied to the inspection pair.
- No evidence of K3's removal behavior in the provided trajectory.

**Cited Trajectory Evidence:**
- **H01 Step 2:** K1 removes AC (A-B indirect).
- **H01 Step 5:** K1 adds DE (A-B direct).
- **H01 Step 1:** K2 removes CD (C-D direct).
- **H01 Step 3:** K2 removes AE (C-D disconnected).
- **H01 Step 4:** K3 adds CE (B-E disconnected).
