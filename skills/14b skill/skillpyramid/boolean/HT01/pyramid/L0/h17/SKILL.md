---
name: HT-ht01-h17
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's final intercity leg is a train (b = true) **and** arrival occurs before 22:00 on the check-in date (d = false), **do not** select Songting Hotel. This case (H17) demonstrates that even with a train arrival (b = true), other factors like early arrival (d = false) and a single-night stay (c = false) may override the default mapping.  

**Observations:**  
- **b = true** (train) is the only true condition in this case.  
- **d = false** (arrival at 19:30) and **c = false** (1-night stay) likely influence the hotel selection.  
- The incorrect submission of "Songting Hotel" suggests that **b = true alone** does not guarantee Songting Hotel.  

**Unresolved Alternatives:**  
- The mapping of conditions to hotels may depend on additional unobserved factors (e.g., meeting times, group size).  
- Further data is needed to confirm whether **b = true** maps to another hotel (e.g., Yunbo or Hechuan) in similar scenarios.  

**Instance-Specific Guidance:**  
If **b = true** and **d = false**, prioritize hotels other than Songting Hotel. Verify if **c** or **e** apply to refine the selection.
