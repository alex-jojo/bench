---
name: state-prediction-r10-h02
description: |
  Provisional Skill
---

### Provisional Skill

**Button K1:**
- **If A and B are disconnected** (no direct track), **add AB**.  
  *Evidence*: Trajectory H02, Step 1: `before` had no AB, `after` added AB.  
- **If A and B are directly connected** (AB exists), **remove AE**.  
  *Evidence*: Trajectory H02, Step 4: `before` had AB and AE; `after` removed AE.  

**Button K3:**
- **If B and E are disconnected** (no direct track), **add BE**.  
  *Evidence*: Trajectory H02, Step 2: `before` had no BE, `after` added BE.  
- **If B and E are directly connected** (BE exists), **add AC**.  
  *Evidence*: Trajectory H02, Step 3: `before` had BE; `after` added AC.  

**Unresolved Cases:**  
- The rule for K3 when B and E are directly connected (adding AC) is based on a single observation. Further evidence is needed to confirm this is a consistent rule.  
- No evidence for K3 when B and E are indirectly connected (other than adding BE).  

**Applicability:**  
- These rules apply to the specific inspection pairs and relationships observed in this trajectory.  
- The same action (e.g., K1) can have different effects depending on the pre-press relationship of its inspection pair.  

**Trajectory ID:** H02  
**Observations:**  
- K1 toggles between adding AB (disconnected) and removing AE (direct).  
- K3 adds BE (disconnected) or AC (direct), but the latter requires further validation.
