---
name: state-prediction-tk05-h08
description: |
  Skill: Valve Action Rules from Trajectory H08
---

### Skill: Valve Action Rules from Trajectory H08

**Observed Rules:**
1. **V1 (A-B):** When A = B (EQUAL), apply delta `[-1, 0, 0, 0]` (decrease A by 1).
2. **V2 (B-C):** When B < C (LOW), apply delta `[1, 0, 1, 0]` (increase A and C by 1).
3. **V3 (C-D):** When C > D (HIGH), apply delta `[0, 0, 0, -1]` (decrease D by 1).

**Applicability:**  
- These rules are confirmed by the trajectory H08, where the specified valve actions and tank comparisons matched the observed level changes.  
- For example, in step 1 of H08, V1 opened with A=B=6 (EQUAL), leading to A decreasing by 1. In step 4, V2 opened with B=5 < C=10 (LOW), leading to A and C increasing by 1. In steps 2 and 7, V3 opened with C > D (HIGH), reducing D by 1.

**Unresolved Cases:**  
- The rules for **V1 when A ≠ B** (e.g., HIGH or LOW) and **V2/V3 for other comparison cases** (e.g., EQUAL or opposite) are not tested in this trajectory.  
- No evidence rules out alternative explanations for unobserved scenarios (e.g., V1 might have different deltas for HIGH/LOW cases).  

**Conclusion:**  
The trajectory supports specific valve rules for the observed comparison cases but leaves other possibilities untested. Future tasks should validate these rules against new scenarios.
