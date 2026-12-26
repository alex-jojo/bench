---
name: state-prediction-tk04-h04
description: |
  Skill: Valve Operation Rules Based on Tank Comparisons
---

### Skill: Valve Operation Rules Based on Tank Comparisons

**Observed Rules (from trajectory H04):**  
1. **V1 (A-B):**  
   - When **A > B** (HIGH), apply `[+1, 0, -1, +1]`.  
   - *Unobserved cases:* EQUAL (A=B) or LOW (A < B).  

2. **V2 (B-C):**  
   - When **B > C** (HIGH), apply `[+1, -1, +1, 0]`.  
   - When **B = C** (EQUAL), apply `[0, +1, +1, 0]`.  
   - When **B < C** (LOW), apply `[0, 0, 0, 0]`.  

3. **V3 (C-D):**  
   - When **C > D** (HIGH), apply `[0, -1, 0, +1]`.  
   - When **C < D** (LOW), apply `[0, 0, 0, -1]`.  
   - *Unobserved case:* EQUAL (C=D).  

**Applicability & Evidence:**  
- The rules above are confirmed by the steps in **trajectory H04**, where each valve action matched the observed changes.  
- **Untested possibilities:** V1 with EQUAL/LOW comparisons, and V3 with EQUAL comparisons. These cases cannot be ruled out or confirmed based on this trajectory alone.  

**Example:**  
In step 1 of H04, V2 was opened when B=C (EQUAL), resulting in `[0, +1, +1, 0]`. In step 5, V2 was opened when B > C (HIGH), applying `[+1, -1, +1, 0]`.  

**Note:** A single trajectory cannot establish universal rules, but these patterns are supported by the evidence provided.
