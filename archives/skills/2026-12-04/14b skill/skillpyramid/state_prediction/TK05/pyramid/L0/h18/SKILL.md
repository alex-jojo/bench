---
name: state-prediction-tk05-h18
description: |
  **Skill:**
---

**Skill:**  
When a valve is opened, the water levels change based on the comparison between its assigned tanks.  
- **V1 (A and B):** If A is HIGH compared to B, A decreases by 1 and B increases by 1.  
- **V2 (B and C):** If B is HIGH compared to C, C increases by 1.  
- **V3 (C and D):** If C is HIGH compared to D, B decreases by 1 and D decreases by 1.  

**Applicability:**  
These rules are supported by trajectory H18, where the comparison was HIGH in each case.  

**Unresolved Cases:**  
The effects of valves when the comparison is EQUAL or LOW are not determined by this data and may vary.  

**Observations:**  
- Trajectory H18 confirms the above rules for HIGH comparisons.  
- No evidence rules out alternative behaviors for EQUAL or LOW comparisons.
