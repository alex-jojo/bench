---
name: state-prediction-tk03-h09
description: |
  Skill: Valve Action Patterns Based on Tank Comparisons with Shared Adjustment
---

```markdown
# Skill: Valve Action Patterns Based on Tank Comparisons with Shared Adjustment

## Supported Rules
- **Valve V1 (A & B comparison):**  
  - **HIGH (A > B):** [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A increases by 1, B unchanged]  
  - **EQUAL (A == B):** A increases by 1, B decreases by 1, C decreases by 1, D unchanged.  

- **Valve V3 (C & D comparison):**  
  - **EQUAL (C == D):** [reuse skill: valve-comparison-adjustment | when: V3 EQUAL | provides: C decreases by 1, D unchanged]  
  - **LOW (C < D):** [reuse skill: valve-comparison-adjustment | when: V3 LOW | provides: C increases by 1, D unchanged]  
  - **HIGH (C > D):** Unresolved (no observed case).

## Applicability
- Rules apply to the observed comparisons in the trajectory (H09).  
- **V1's HIGH case** is validated by steps 2, 4, 5, 6.  
- **V3's EQUAL and LOW cases** are validated by steps 1, 3, 7, 8.  

## Unresolved Cases
- **V1's EQUAL (A == B)** and **V3's HIGH (C > D)** comparisons lack evidence.  
- **V2 (B & C comparison)** is not tested in the trajectory.  

## Evidence Rules Out
- **V1's effect on C/D** when A > B: No change to C/D, contradicting untested assumptions.  
- **V3's effect on A/B** when C < D: Changes are constrained to C, not other tanks.  

## Notes
- All changes occur simultaneously per valve opening.  
- Tank levels are clamped to zero if below zero (not observed in this trajectory).
