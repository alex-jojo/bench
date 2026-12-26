---
name: HT-ht01-h13
description: |
  **Skill:**
---

**Skill:**  
When the lead guest takes a high-speed train (condition b is true) and the arrival is at or after 22:00 (condition d is true), the hotel is selected as **Qinglan Hotel**. This is confirmed by the example where the correct answer is Qinglan Hotel, and the conditions b and d are met.  

**Observations:**  
- **Condition b (train)** is true, overriding other conditions.  
- **Condition d (arrival after 22:00)** is also true, but the hotel selection is determined by condition b.  
- **Condition e (first visit)** is true but not directly linked to the hotel choice in this case.  

**Unresolved Alternatives:**  
- The mapping between condition b and Qinglan Hotel is not explicitly defined, but the example confirms it.  
- Other conditions (e.g., condition d) may also influence the choice, but the example shows that condition b is the decisive factor.  

**Instance-Specific Guidance:**  
- If the lead guest arrives by train and meets the 22:00 cutoff, **Qinglan Hotel** is the correct choice.  
- Always prioritize condition b (train) when it is true, as it overrides other conditions.
