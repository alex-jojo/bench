---
name: HT-ht05-h08
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is by train (b = true) AND the booking covers three consecutive nights (c = true), choose **Yunbo Hotel**. This condition takes precedence over others. The submitted label (Qinglan Hotel) was incorrect because the first applicable condition (b AND c) maps to Yunbo Hotel, not the default.  

**Observations:**  
- **b = true** (high-speed train into the city).  
- **c = true** (three consecutive nights).  
- **a = false** (meeting at 09:30, not before 09:00).  
- **d = false** (arrival at 20:30, before 22:00).  
- **e = false** (lead guest has visited before).  
- **f = true** (two travelers).  

**Unresolved Alternative:**  
If the first condition (b AND c) were not explicitly tied to Yunbo Hotel, the second condition (f AND d = false) might instead map to **Hechuan Hotel**. However, the evidence rules out Qinglan Hotel as the default.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **b AND c** (train + 3+ nights) to select Yunbo Hotel. Avoid defaulting to Qinglan unless all conditions fail.
