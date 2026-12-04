---
name: state-prediction-r09-h17
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Skill:**  
Pressing a button toggles the track between its assigned pair of stations. If the stations are *directly* connected (a track exists between them), the track is **removed**. If they are *indirectly* or *disconnected*, the track is **added**.

**Evidence from Trajectory H17:**  
- **K2 (CD):**  
  - Before: CD is direct (exists in initial tracks).  
  - After: CD is removed. ✅ Matches rule.  
- **K3 (BE):**  
  - Step 2: B and E are **indirectly** connected (via D-A-C). Pressing K3 should **add** BE. However, the after state shows BE is **not added** (AD is removed instead). ❓ *Conflict* (unresolved).  
  - Step 3: B and E are **disconnected**. Pressing K3 adds BE. ✅ Matches rule.  
- **K1 (AB):**  
  - Step 4: A and B are **disconnected**. Pressing K1 adds AB. ✅ Matches rule.  

**Unresolved Case:**  
The step 2 discrepancy (K3 removing AD instead of adding BE) cannot be explained by the current rule. This may reflect an error in the data or an untested edge case (e.g., a button affecting a non-assigned track in certain states). However, the rule is **supported** in other steps and aligns with the public feedback semantics.  

**Applicability:**  
This rule applies to all buttons in this instance, assuming the action is determined by the relationship between the assigned pair of stations. Unresolved cases (e.g., step 2) require further testing.  

**Citations:**  
- Trajectory H17, steps 1 (K2), 3 (K3), and 4 (K1) confirm the rule.  
- Step 2 (K3) contradicts the rule, but cannot be ruled out due to insufficient data.
