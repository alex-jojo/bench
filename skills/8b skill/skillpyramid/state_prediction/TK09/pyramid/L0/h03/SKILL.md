---
name: state-prediction-tk09-h03
description: |
  Skill: Valve Behavior Rules from Trajectory H03
---

### Skill: Valve Behavior Rules from Trajectory H03

**Supported Rules:**
- **Valve V2 (B and C):**  
  When **B > C** (HIGH), apply **[B: +1, C: -1]**.  
  *Observed in steps 3, 4, 5, 7.*  
- **Valve V3 (C and D):**  
  When **C < D** (LOW), apply **[C: 0, D: +1]**.  
  *Observed in steps 1, 2, 6.*  

**Unresolved Cases:**  
- **V2:** Rules for **B == C** (EQUAL) or **B < C** (LOW) are untested.  
- **V3:** Rules for **C == D** (EQUAL) or **C > D** (HIGH) are untested.  
- **V1:** Not used in the trajectory; rules are unknown.  

**Evidence:**  
- Trajectory H03 confirms consistent deltas for V2 (HIGH) and V3 (LOW).  
- All changes are applied simultaneously, with levels clamped to ≥0.  

**Limitations:**  
- Single trajectory cannot establish universal rules; other cases remain possible.  
- No evidence of budget exhaustion or alternative delta patterns.  

This skill applies only to the observed cases in H03 and does not generalize to untested scenarios.
