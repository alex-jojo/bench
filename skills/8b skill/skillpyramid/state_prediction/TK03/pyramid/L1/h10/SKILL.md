---
name: state-prediction-tk03-h10
description: |
  Skill: Valve V2 Behavior Based on B-C Comparison with Reuse
---

### Skill: Valve V2 Behavior Based on B-C Comparison  
**Applicability:** Only for valve V2 in the context of this instance.  

**Supported Rules:**  
1. **EQUAL (B = C):**  
   - [reuse skill: valve-comparison-adjustment | when: B-C comparison | provides: deterministic V2 adjustments]  
   *Evidence:* Trajectory H10's first step: [2,3,3,7] → [1,3,2,7] (B and C equal → A and C change).  

2. **HIGH (B > C):**  
   - [reuse skill: valve-comparison-adjustment | when: B-C comparison | provides: deterministic V2 adjustments]  
   *Evidence:* Trajectory H10's steps 2–4: [1,3,2,7] → [1,3,2,8] (B > C → D increases).  

**Unresolved Case:**  
3. **LOW (B < C):**  
   - **Effect is untested.**  
   *Reason:* No observed examples in the trajectory where B < C.  

**Key Observations:**  
- Opening V2 affects **all four tanks** simultaneously, with changes dependent on the B-C comparison.  
- The skill rules are derived from the recorded trajectory (H10) and its terminal success.  
- **LOW case remains a possibility** but is not validated by the provided data.  

**Caveats:**  
- Assumes the fixed four-tank changes per comparison case apply consistently.  
- No evidence rules out alternative patterns for LOW, but the trajectory does not test it.
