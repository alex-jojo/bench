---
name: state-prediction-tk10-h20
description: |
  Skill: Valve Impact Rules from Trajectory H20 with Tank Comparison Adjustment
---

# Skill: Valve Impact Rules from Trajectory H20

## Supported Rules
- **V2 (B & C comparison):**  
  [reuse skill: tank-comparison-adjustment | when: B == C | provides: comparison adjustment]  
  [reuse skill: tank-comparison-adjustment | when: B > C | provides: comparison adjustment]  
  [reuse skill: tank-comparison-adjustment | when: B < C | provides: comparison adjustment]  

- **V1 (A & B comparison):**  
  [reuse skill: tank-comparison-adjustment | when: A > B | provides: comparison adjustment]  
  [reuse skill: tank-comparison-adjustment | when: A <= B | provides: comparison adjustment]  

- **V3 (C & D comparison):**  
  [reuse skill: tank-comparison-adjustment | when: C < D | provides: comparison adjustment]  
  [reuse skill: tank-comparison-adjustment | when: C >= D | provides: comparison adjustment]  

## Applicability
- Rules apply only to the observed comparison cases in **trajectory H20**.  
- **Unresolved cases** (e.g., V2 when B < C, V1 when A ≤ B, V3 when C ≥ D) remain untested and could vary.  
- Changes are applied **simultaneously** to all four tanks, with levels clamped to zero if negative.

## Evidence
- **Trajectory H20** provides consistent patterns for HIGH/EQUAL cases but lacks data for LOW cases for all valves.  
- The terminal reward of 0 indicates the goal [13,0,0,2] was not achieved, but this does not invalidate the derived rules.  
- Individual steps may contain correct changes (e.g., V1's HIGH case) even if the overall sequence fails.
