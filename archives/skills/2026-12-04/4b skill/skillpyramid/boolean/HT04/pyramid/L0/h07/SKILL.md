---
name: HT-ht04-h07
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Hechuan Hotel**.  

**Explanation:**  
In the example, the first meeting starts at 08:30 (before 09:00), satisfying **a**. This triggers the Hechuan Hotel selection. Conditions **b** (train) and **c** (two nights) are also true but are evaluated after **a**, so they do not override the decision. The default (d) is false, and other facts (e, f) are not part of the conditions in this case.  

**Unresolved Alternatives:**  
- If **a** is false, the hotel may depend on **b** (train) or **c** (stay duration), but this requires further examples.  
- The mapping of **b** or **c** to hotels is not determined here.  

**Instance-Specific Guidance:**  
Check **a** first. If true, choose **Hechuan Hotel**. Otherwise, evaluate **b** or **c** (if applicable).
