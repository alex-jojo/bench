---
name: state-prediction-tk06-h05
description: |
  Provisional Skill: Valve Behavior Based on Tank Comparisons
---

### Provisional Skill: Valve Behavior Based on Tank Comparisons

**Observed Rules:**
- **V2 (B vs C):**
  - If **B is LOW** compared to C (e.g., [5,8]), opening V2 increases **A by 1**, decreases **C by 1**, and decreases **D by 1** (Trajectory H05, Step 1).
  - If **B is HIGH** compared to C (e.g., [7,6]), opening V2 increases **C by 1** and decreases **D by 1** (Trajectory H05, Step 4).

- **V3 (C vs D):**
  - If **C is HIGH** compared to D (e.g., [7,6]), opening V3 increases **B by 1**, decreases **C by 1**, and increases **D by 1** (Trajectory H05, Step 2).
  - If **C is LOW** compared to D (e.g., [6,7]), opening V3 increases **B by 1** and decreases **D by 1** (Trajectory H05, Step 3).

**Applicability:**  
These rules apply when the valve is opened *only* for the specified comparison state (LOW/HIGH/EQUAL) of its assigned tanks. The changes to other tanks (e.g., A or B for V2/V3) are inferred from the observed trajectory.

**Unresolved Cases:**  
- The effect of **EQUAL** comparisons (B=C or C=D) for any valve is **untested** in this trajectory.  
- The impact of opening a valve **multiple times** in the same comparison state (e.g., V3 when C is LOW) is **not ruled out** but not confirmed here.  

**Evidence:**  
- Trajectory H05 confirms the above rules for V2 and V3 under LOW/HIGH states.  
- No evidence contradicts these patterns in this instance.
