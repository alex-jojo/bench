---
name: state-prediction-tk06-h03
description: |
  Skill: Valve Effect Inference Based on Comparison States
---

```markdown
# Skill: Valve Effect Inference Based on Comparison States

## Supported Rules
- **V1 (A & B):**  
  - When **A < B** (LOW): Decrease A by 1.  
  - When **A > B** (HIGH): Increase B by 1.  
  - When **A == B** (EQUAL): No change.  

- **V2 (B & C):**  
  - When **B < C** (LOW): Decrease B by 1.  
  - When **B > C** (HIGH): Increase C by 1.  
  - When **B == C** (EQUAL): No change.  

- **V3 (C & D):**  
  - When **C < D** (LOW): Decrease D by 1.  
  - When **C > D** (HIGH): Increase D by 1.  
  - When **C == D** (EQUAL): Increase A by 1.  

## Applicability
- **V1** and **V2** follow standard comparison-based adjustments to their assigned tanks.  
- **V3** deviates by increasing **A** when **C == D**, suggesting an untested rule for C&D equality.  
- All changes occur simultaneously and are clamped to ≥0.  

## Unresolved Cases
- **V3**'s behavior when **C < D** (LOW) is unobserved in the trajectory.  
- **V3**'s effect on **D** during **C > D** (HIGH) is inferred but not directly validated.  
- **V2**'s behavior during **B == C** (EQUAL) is untested.  

## Evidence
- Trajectory **H03** confirms **V1**'s LOW rule (A < B → A-1) and **V3**'s EQUAL rule (C == D → A+1).  
- **V3**'s HIGH rule (C > D → B+1, C-1, D-1) is inferred from step 7 but lacks direct validation.  
``` 

This skill highlights observed patterns while noting unresolved cases, ensuring adaptability to future scenarios.
