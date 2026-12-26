---
name: state-prediction-r12-h09
description: |
  Skill: Button Press Effects and Connectivity Classification
---

### Skill: Button Press Effects and Connectivity Classification

**Observed Rules:**
- **K2 (CD):** [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button pressed | provides: CD track toggled based on pre-press relationship]
- **K1 (AB):** Adds **AB** if absent.  
  - *Evidence:*  
    - Step 6: Pressed K1 on `[AE, BD, CD, DE]` → added AB → `[AB, AE, BD, CD, DE]`.  
  - *Inconsistency:* Step 1 shows K1 added **AE** instead of AB. This may be an error or untested behavior.  

- **K3 (BE):** Effects are inconsistent.  
  - *Evidence:*  
    - Step 2: Pressed K3 on `[AE, CD, CE, DE]` → added **BD**.  
    - Step 4: Pressed K3 on `[AE, BD, CE, DE]` → removed **CE**.  
  - *Unresolved:* No clear pattern; further testing required.  

**Connectivity Classification Before Press:**  
- **K1 (AB):**  
  - Step 1: `disconnected` (no route between A and B).  
  - Step 6: `indirect` (A-E-D-B).  
- **K2 (CD):**  
  - Step 3: `direct` (CD present).  
  - Step 5: `disconnected` (CD absent).  
- **K3 (BE):**  
  - Step 2: `disconnected` (no route between B and E).  
  - Step 4: `indirect` (B-D-E).  

**Unresolved Cases:**  
- K1's effect in Step 1 (adding AE instead of AB) contradicts the inspection pair. This may be a data error or an untested edge case.  
- K3's behavior remains ambiguous.  

**Conclusion:**  
Use K2 reliably to toggle CD via the shared atomic skill. For K1 and K3, verify state-specific effects with additional observations.
