---
name: HT-ht01-h20
description: |
  **Skill:** If the stay is for at least three consecutive nights (condition c is true), the contract hotel is **Hechuan Hotel**.
---

**Skill:** If the stay is for at least three consecutive nights (condition c is true), the contract hotel is **Hechuan Hotel**.  

**Evidence:**  
- The trip specifies a 3-night stay (c = true).  
- The first true condition in the evaluation process is **c**, leading to Hechuan Hotel.  

**Unresolved Alternatives:**  
- If the stay were shorter than three nights (c = false), the default would apply.  
- Other conditions (e.g., first visit, arrival time) may also influence the choice but are not explicitly tied to the hotel in this case.  

**Instance-Specific Guidance:**  
- Confirm that the stay duration meets the three-night threshold.  
- If the first true condition is **d** (arrival at 22:00 or later), the hotel selection might differ.  
- The lead guest being alone (f = false) does not override the three-night rule.  

**Note:** This skill is based on the given example and may not account for all edge cases. Further data is needed to refine rules for other conditions.
