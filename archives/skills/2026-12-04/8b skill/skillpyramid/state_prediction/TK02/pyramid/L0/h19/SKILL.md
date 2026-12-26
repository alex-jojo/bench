---
name: state-prediction-tk02-h19
description: |
  Skill: Valve Effects Based on Tank Comparison
---

### Skill: Valve Effects Based on Tank Comparison  
**Rule:** When a valve is opened, the **left tank** (connected to the valve) increases by **1**, and the **right tank** remains unchanged. This applies regardless of the comparison (HIGH, EQUAL, LOW) between the tanks.  

**Applicability:**  
- **V1 (A-B):** Increases A by 1 if opened.  
- **V2 (B-C):** Increases B by 1 if opened.  
- **V3 (C-D):** Increases C by 1 if opened.  

**Observations from Trajectory H19:**  
- **Step 1 (V1, A-B):** A=6, B=6 → EQUAL → A increases to 7.  
- **Step 2 (V2, B-C):** B=6, C=9 → LOW → B increases to 7.  
- **Step 3 (V3, C-D):** C=9, D=5 → HIGH → C increases to 10.  
- **Step 5 (V1, A-B):** A=6, B=7 → LOW → A increases to 7.  
- **Step 6 (V1, A-B):** A=7, B=7 → EQUAL → A increases to 8.  
- **Step 7 (V3, C-D):** C=11, D=4 → HIGH → C increases to 12.  

**Unresolved Cases:**  
- **Comparison Impact:** The rule assumes the comparison does not affect the valve's effect. However, the problem statement implies comparison-based changes. This discrepancy remains untested in the provided data.  
- **Edge Cases:** If a valve is opened when the left tank is already at its maximum (e.g., A=9, B=8), the increase would still occur, but tank levels would not exceed the budget constraints.  

**Conclusion:** The observed pattern aligns with the rule that opening any valve increases the left tank by 1, regardless of comparison. This rule is supported by all steps in the trajectory but does not account for potential comparison-dependent variations.
