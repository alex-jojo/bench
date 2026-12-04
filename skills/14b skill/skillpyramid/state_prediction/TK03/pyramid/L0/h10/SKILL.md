---
name: state-prediction-tk03-h10
description: |
  Skill: Valve V2 Behavior Based on B-C Comparison
---

### Skill: Valve V2 Behavior Based on B-C Comparison

**Supported Rules:**
- **When V2 is opened and B = C (EQUAL):**  
  - **A** decreases by 1.  
  - **C** decreases by 1.  
  - **B** and **D** remain unchanged.  
  *(Observed in trajectory H10, step 1: [2,3,3,7] → [1,3,2,7].)*  

- **When V2 is opened and B > C (HIGH):**  
  - **D** increases by 1.  
  - **A**, **B**, and **C** remain unchanged.  
  *(Observed in trajectory H10, steps 2–4: [1,3,2,7] → [1,3,2,10].)*  

**Applicability:**  
This rule applies to any scenario where V2 is the only active valve and the comparison between B and C is EQUAL or HIGH.  

**Unresolved Cases:**  
- **B < C (LOW):** No evidence is available to determine the effect of opening V2 in this case. The trajectory does not include such a scenario.  

**Evidence Summary:**  
- Trajectory H10 confirms the above rules for EQUAL and HIGH comparisons.  
- Other possibilities (e.g., B < C) remain untested and require further observation.
