---
name: state-prediction-tk02-h08
description: |
  Skill: Valve Adjustment Based on Tank Comparisons
---

```markdown
# Skill: Valve Adjustment Based on Tank Comparisons

**Observed Rules:**
- **V1 (A & B):** When A is **LOW** compared to B, opening V1 increases A by 1 (B unchanged).  
  - *Evidence:* Trajectory H08 steps 4 and 7 (A: 6→7, 5→6).

- **V2 (B & C):** When B is **LOW** compared to C, opening V2 decreases A by 1, increases B by 1, and increases D by 1 (C unchanged).  
  - *Evidence:* Trajectory H08 steps 1, 3, 5, 6 (e.g., A: 8→7, B: 6→7, D: 7→8).

- **V3 (C & D):** When C is **HIGH** compared to D, opening V3 increases C by 1 (others unchanged).  
  - *Evidence:* Trajectory H08 step 2 (C: 10→11).

**Unresolved Cases:**
- **EQUAL or HIGH comparisons** for any valve are **untested** (e.g., V2 when B ≥ C, V1 when A ≥ B, V3 when C ≤ D).  
- **No evidence** for changes to C or D when V2 is opened under different comparisons.

**Applicability:**  
Use observed rules for **LOW comparisons**. Avoid assumptions for other cases; further testing required.
```
