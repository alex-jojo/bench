---
name: HT-ht10-h20
description: |
  **Skill:** When the lead guest arrives by train (condition b is true), the hotel is **Songting Hotel**. This is confirmed by the example where the lead guest took a high-speed train and the correct label was Songting Hotel.
---

**Skill:** When the lead guest arrives by train (condition b is true), the hotel is **Songting Hotel**. This is confirmed by the example where the lead guest took a high-speed train and the correct label was Songting Hotel. 

**Instance-Specific Guidance:**  
- **Condition b (train arrival)** is the first true condition in this case, overriding other conditions.  
- **Condition d (arrival at 22:30)** is also true, but since condition b is evaluated first, it takes precedence.  
- **Condition f (multiple guests)** is false, but this does not affect the selection in this case.  

**Unresolved Alternatives:**  
- If the lead guest arrives by flight (condition b false), the hotel selection would depend on other conditions (e.g., condition d or default).  
- The exact criteria for other hotels (Yunbo, Hechuan, Qinglan) are not specified in this example, but they would be determined by other conditions or defaults.  

**Supporting Trajectory ID:** H20.
