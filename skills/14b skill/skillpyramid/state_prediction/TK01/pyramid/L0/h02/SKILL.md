---
name: state-prediction-tk01-h02
description: |
  **Skill:**
---

**Skill:**  
- **V1 when A=B:** Increases B by 1 (observed in H02 step 1).  
- **V1 when A>HIGH B:** Increases A and C by 1 (observed in H02 steps 4 and 6).  
- **V3 when C>HIGH D:** Increases A and C by 1 (observed in H02 steps 2 and 3).  
- **V2 when B<LOW C:** No changes (observed in H02 step 5).  

**Unresolved Cases:**  
- V1's behavior when A < B (LOW) is untested.  
- V3's behavior when C = D or C < D is untested.  
- V2's behavior when B = C or B > C is untested.  

**Evidence:**  
- H02 confirms specific valve responses for observed comparisons.  
- No evidence rules out alternative explanations for untested cases.
