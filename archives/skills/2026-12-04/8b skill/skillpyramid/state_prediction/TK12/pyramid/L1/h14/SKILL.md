---
name: state-prediction-tk12-h14
description: |
  Skill: Valve Effects Based on Comparison with Reused Adjustment Logic
---

## Skill: Valve Effects Based on Comparison

### Supported Rules
- **V1 (A & B):**  
  [reuse skill: adjust-left-tank-by-comparison | when: V1 is opened | provides: adjusts A based on A-B comparison]  
  - Example: In steps 1, 3, 4, and 6, opening V1 reduced A by 1 (or kept it at 0) while B remained the same.  

- **V2 (B & C):**  
  [reuse skill: adjust-left-tank-by-comparison | when: V2 is opened | provides: adjusts B based on B-C comparison]  
  - Unresolved: Limited evidence. Opening V2 with LOW (B < C) in steps 5 and 7 resulted in no change, but this could be due to tank limits or untested scenarios.  

- **V3 (C & D):**  
  [reuse skill: adjust-left-tank-by-comparison | when: V3 is opened | provides: adjusts C based on C-D comparison]  
  - Example: Step 2 showed C (10) → 9 and D (9) → 9 when V3 was opened with HIGH.  

### Observations
- Confirmed: V1 and V3 have consistent effects for HIGH/EQUAL and HIGH comparisons, respectively.  
- Untested: V2’s behavior for LOW and EQUAL comparisons remains unverified.  

### Notes
- The trajectory achieved the goal but exhausted the budget, suggesting optimal steps were taken.  
- Valve effects depend on comparison and tank levels, with zero constraints applied.
