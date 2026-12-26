---
name: HT-ht10-h17
description: |
  **Skill:**
---

**Skill:**  
If the lead guest arrives by train (condition b is true), the hotel is **Hechuan Hotel**. If the arrival is at 22:00 (condition d is true) and the booking covers three nights (condition c is true), the hotel is **Yunbo Hotel**. If no conditions apply, the default is **Qinglan Hotel**.  

**Observations:**  
- **Condition b (train arrival)** is true.  
- **Condition d (arrival at 22:00)** and **condition c (three nights)** are also true.  
- **Condition a (meeting at 09:00)** is false.  
- **Condition e (first visit)** and **condition f (two travelers)** are true, but not part of the evaluated conditions.  

**Unresolved Alternatives:**  
- The mapping of condition b to "Hechuan Hotel" is untested.  
- If condition d or c were prioritized over b, the result might differ.  

**Conclusion:**  
The correct hotel is **Hechuan Hotel** (condition b). The submitted "Qinglan Hotel" was incorrect.
