---
name: state-prediction-tk03-h16
description: |
  Skill: Valve Action Rules for Tank Level Changes with Reuse
---

### Skill: Valve Action Rules for Tank Level Changes  
**Applicability:** Based on the trajectory `H16`, the following rules are supported for valve actions. Other cases remain unresolved.  

#### **Valve V3 (C & D):**  
- **LOW (C < D):**  
  [reuse skill: valve-comparison-adjustment | when: Valve V3 LOW (C < D) | provides: Adjust C and D based on comparison]  
- **EQUAL (C == D):**  
  [reuse skill: valve-comparison-adjustment | when: Valve V3 EQUAL (C == D) | provides: Adjust C and D based on comparison]  
- **HIGH (C > D):**  
  *Unresolved* (not observed in trajectory).  

#### **Valve V2 (B & C):**  
- **EQUAL (B == C):**  
  [reuse skill: valve-comparison-adjustment | when: Valve V2 EQUAL (B == C) | provides: Adjust B and C based on comparison]  
- **HIGH (B > C):**  
  D: +1  
  *Example:* Initial [7,8,7,9] → [7,8,7,10]  
- **LOW (B < C):**  
  *Unresolved* (not observed in trajectory).  

#### **Valve V1 (A & B):**  
- *No observations in trajectory.*  

**Unresolved Cases:**  
- **V3 HIGH (C > D)** and **V2 LOW (B < C)** remain untested.  
- **V1** behavior is not determined.  

**Evidence:**  
- Trajectory `H16` confirms rules for V3 (LOW/EQUAL) and V2 (EQUAL/HIGH).  
- Changes are applied simultaneously to all tanks, not just connected ones.  
- Negative levels are clamped to zero (e.g., [8,8,8,9] → [7,8,7,9] after V2).  

**Note:** This skill applies only to the observed cases. Unresolved scenarios require further experimentation.
