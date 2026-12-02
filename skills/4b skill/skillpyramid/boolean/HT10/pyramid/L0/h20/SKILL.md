---
name: HT-ht10-h20
description: |
  **Skill:** When the lead guest arrives by train (condition b is true), the required hotel is **Songting Hotel**.
---

**Skill:** When the lead guest arrives by train (condition b is true), the required hotel is **Songting Hotel**.  

**Explanation:**  
In the given instance, the lead guest took a high-speed train (condition b is true). The first true condition evaluated was **b**, which triggered the selection of **Songting Hotel**. This aligns with the feedback confirming the correct label.  

**Unresolved Alternatives:**  
- If the lead guest arrives by train (b true), other hotels (e.g., Yunbo, Hechuan, Qinglan) could be possible if the policy varies, but the example explicitly maps train arrival to Songting.  
- The three conditions evaluated were **a (false)**, **b (true)**, and **c (true)**, with **b** being the first true condition. The default (d) was not used.  

**Instance-Specific Guidance:**  
- Prioritize condition **b** (train arrival) when true, as it directly determines the hotel in this case.  
- If the lead guest arrives by train, **Songting Hotel** is the required choice based on the example.
