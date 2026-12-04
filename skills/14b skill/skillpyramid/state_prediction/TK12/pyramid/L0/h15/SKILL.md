---
name: state-prediction-tk12-h15
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), A decreases by 1, C increases by 1, D decreases by 1. B remains unchanged.  
  *Evidence from H15 steps 1 and 3.*  
- **V2 (B-C):** When B < C (LOW), C increases by 1, D decreases by 1. A and B remain unchanged.  
  *Evidence from H15 step 4.*  
- **V3 (C-D):** When C > D (HIGH), B increases by 1, C decreases by 1. A and D remain unchanged.  
  *Evidence from H15 steps 5–8.*  

**Unresolved Cases:**  
- Effects for V1 in EQUAL or LOW comparisons, and V2/V3 in other comparison states (e.g., EQUAL, HIGH for V2) are **untested** in this trajectory.  
- No evidence rules out alternative behaviors for unobserved cases.  

**Applicability:**  
These rules apply to the observed conditions in H15. Other scenarios require further testing.  

**Example:**  
In H15, opening V1 when A > B caused A to decrease and D to decrease, consistent with the observed rule.
