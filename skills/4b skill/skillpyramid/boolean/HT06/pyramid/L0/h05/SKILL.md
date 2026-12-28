---
name: HT-ht06-h05
description: |
  **Skill:** When the lead guest travels by train (condition b is true), the hotel is **Yunbo Hotel**.
---

**Skill:** When the lead guest travels by train (condition b is true), the hotel is **Yunbo Hotel**.  

**Explanation:**  
In the provided example, the lead guest's transport is a high-speed train (condition b is true). The three conditions are evaluated in order:  
1. **Condition a** (meeting before 09:00) is false (meeting starts at 08:30).  
2. **Condition b** (train) is true, so the hotel is selected based on this rule.  
3. **Condition c** (three nights) is true but is not the first valid condition.  

The rule for condition b (train) maps to **Yunbo Hotel** in this case.  

**Unresolved Alternatives:**  
- If condition d (arrival at or after 22:00) is true, another hotel might be selected.  
- The default (e.g., Qinglan Hotel) applies only if all three conditions are false.  

**Instance-Specific Guidance:**  
- For train travel, **Yunbo Hotel** is the correct choice.  
- Verify that the lead guest’s first visit (e) and group size (f) align with the conditions.
