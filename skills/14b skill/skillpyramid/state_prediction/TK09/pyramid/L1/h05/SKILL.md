---
name: state-prediction-tk09-h05
description: |
  Skill: Valve Action Outcomes from Trajectory H05 (with shared logic reuse)
---

### Skill: Valve Action Outcomes from Trajectory H05

**Observed Rules:**
- **V1 (A-B)**: When **A > B (HIGH)**, opening V1 results in:  
  - A: **unchanged**  
  - B: **-1**  
  - C: **+1**  
  - D: **+1**  
  *(Confirmed in steps 1–3 of H05)*  

- **V2 (B-C)**: When **B < C (LOW)**, opening V2 results in:  
  - A: **unchanged**  
  - B: **unchanged**  
  - C: **unchanged**  
  - D: **+1**  
  *(Confirmed in step 4 of H05)*  

**Untested Possibilities:**  
- No evidence for V1 behavior in **EQUAL** or **LOW** comparisons.  
- No evidence for V2 behavior in **HIGH** or **EQUAL** comparisons.  
- No evidence for V3 (C-D) behavior in any comparison.  

**Unruled-Out Cases:**  
- Other valve actions (e.g., V2 when B ≥ C) remain untested and could have different outcomes.  

**Applicability:**  
This skill applies to scenarios where the observed comparison and valve match the trajectory’s conditions. Use caution for untested cases.  

**Workflow (Revised):**
1. Identify the valve to open (V1, V2, or V3).
2. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: tank level changes based on comparison]
3. The shared skill will apply predefined effect rules for the valve and comparison state, including the trajectory-specific rules documented in this skill.

**Trajectory Evidence:**  
- **H05**: Steps 1–3 (V1 HIGH → [0, -1, +1, +1]), Step 4 (V2 LOW → [0, 0, 0, +1]).
