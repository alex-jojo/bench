---
name: HT-ht05-h07
description: |
  **Skill:**
---

**Skill:**  
When the lead guest arrives at or after 22:00 on the check-in date (d = true) and travels by train (b = true), the hotel is **Yunbo Hotel**. This condition overrides others. If the stay is for two nights (c = false) and the lead guest is alone (f = false), the default is **Qinglan Hotel**, but this case satisfies the second condition, so **Yunbo Hotel** is correct.  

**Observations:**  
- **d = true** (arrival at 22:30) and **b = true** (train) satisfy the second condition.  
- **a = false**, **c = false**, and **f = false** rule out other conditions.  
- **e = true** (first visit) is not a condition but a fact used in the mapping.  

**Unresolved Alternative:**  
If the arrival time were before 22:00 (d = false), the default would apply, but this case meets the second condition.  

**Label:** Yunbo Hotel
