---
name: state-prediction-tk01-h13
description: |
  **Skill: Valve Operation Based on Tank Comparisons**
---

**Skill: Valve Operation Based on Tank Comparisons**

**Supported Rules:**
- **V1 (A-B):** When A is **HIGH** compared to B, opening V1 increases **A by 1** and **C by 1**.  
- **V2 (B-C):** When B is **HIGH** compared to C, opening V2 increases **B by 1** and **D by 1**.  
- **V3 (C-D):** When C is **LOW** compared to D, opening V3 decreases **C by 1** and increases **D by 1**.  

**Applicability:**  
These rules are derived from the successful trajectory **H13**, where the observed changes matched these patterns. For example:  
- In step 3 (V1 opened with A=8 > B=5), A increased to 9 and C increased to 4.  
- In step 2 (V2 opened with B=4 > C=3), B increased to 5 and D increased to 7.  
- In step 1 (V3 opened with C=4 < D=5), C decreased to 3 and D increased to 6.  

**Unresolved Cases:**  
- The effects of **EQUAL** comparisons (e.g., A=B, B=C, C=D) or **LOW** comparisons for V1/V2 are not tested in this trajectory.  
- Alternative explanations for changes (e.g., valve interactions with other tanks) remain possible but are not ruled out by this data.  

**Evidence:**  
- Trajectory **H13** confirms the rules for **HIGH** comparisons in V1/V2 and **LOW** in V3.  
- No evidence contradicts these rules in this instance.  

**Note:** These rules are specific to the observed behavior in this trajectory and may not generalize without further testing.
