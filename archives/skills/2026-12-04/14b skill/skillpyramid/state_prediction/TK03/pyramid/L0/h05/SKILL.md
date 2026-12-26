---
name: state-prediction-tk03-h05
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):** When A is HIGH compared to B, opening V1 increases A by +1 and leaves B unchanged.  
  *Evidence:* Trajectory H05, Step 1: `[8,5,10,3]` → `[9,5,10,3]` (A=8 > B=5 → A+1).

- **V2 (B-C):** When B is LOW compared to C, opening V2 decreases B by -1 and increases C by +1.  
  *Evidence:* Trajectory H05, Step 2: `[9,5,10,3]` → `[8,4,11,3]` (B=5 < C=10 → B-1, C+1).

- **V3 (C-D):** When C is HIGH compared to D, opening V3 decreases C by -1 and leaves D unchanged.  
  *Evidence:* Trajectory H05, Steps 3–4: `[8,4,11,3]` → `[8,4,10,3]` → `[8,4,9,3]` (C=11 > D=3 → C-1).

**Applicability:**  
These rules apply to the observed comparison states in the trajectory. They are specific to the cases where the left tank (A/B/C) is HIGH, LOW, or EQUAL to the right tank (B/C/D) when the valve is opened.

**Unresolved Cases:**  
- No evidence for V1 when A is EQUAL or LOW to B.  
- No evidence for V2 when B is EQUAL or HIGH to C.  
- No evidence for V3 when C is EQUAL or LOW to D.  

**Note:** These rules are provisional and derived from a single trajectory. Alternative explanations (e.g., different changes for untested comparisons) remain possible.
```
