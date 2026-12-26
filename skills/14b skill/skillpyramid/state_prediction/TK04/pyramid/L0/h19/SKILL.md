---
name: state-prediction-tk04-h19
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

### Skill: Valve Effects Based on Tank Comparisons

**Observed Rules:**  
- **V1 (A-B):** When A < B (LOW), B increases by 1.  
  - Example: Trajectory H19, step 2: [3,8,11,8] → [3,9,11,8].  
- **V2 (B-C):** When B < C (LOW), D increases by 1.  
  - Example: Trajectory H19, steps 1, 3–5: [3,8,11,7] → [3,8,11,8], etc.  
- **V3 (C-D):** When C == D (EQUAL), D increases by 1.  
  - Example: Trajectory H19, step 6: [3,9,11,11] → [3,9,11,12].  

**Applicability:**  
These rules apply to the observed comparison cases in the provided trajectory. The changes are applied **simultaneously** to all four tanks, with unmentioned tanks unchanged and negative levels clamped to zero.  

**Unresolved Cases:**  
- **V1 (A-B):** Effects for A > B (HIGH) or A == B (EQUAL) are untested.  
- **V2 (B-C):** Effects for B > C (HIGH) or B == C (EQUAL) are untested.  
- **V3 (C-D):** Effects for C > D (HIGH) or C < D (LOW) are untested.  

**Evidence:**  
- Trajectory H19 confirms the rules for the observed cases.  
- No evidence contradicts these rules in the provided data.  

**Note:** A single trajectory cannot establish universal rules. Alternative explanations (e.g., valve-specific deltas for other comparison cases) remain possible.
