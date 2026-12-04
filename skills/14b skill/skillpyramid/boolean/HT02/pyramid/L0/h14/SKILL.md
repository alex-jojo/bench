---
name: HT-ht02-h14
description: |
  **Skill:**
---

**Skill:**  
When the lead guest uses a train (b = true) **AND** the stay covers at least three consecutive nights (c = true), select **Hechuan Hotel**.  

**Evidence:**  
- Trajectory H14 confirms this rule: the lead guest took a high-speed train (b = true) and stayed three consecutive nights (c = true), resulting in **Hechuan Hotel**.  
- Other facts (e.g., arrival time before 22:00, not first visit, solo travel) are irrelevant here.  

**Unresolved Alternatives:**  
- This rule does not exclude other conditions (e.g., d, a, or e) from applying in different scenarios.  
- No evidence yet confirms whether train + 3 nights overrides other conditions (e.g., d or e).  

**Instance-Specific Guidance:**  
Prioritize the **train + 3-night stay** combination (b AND c) for **Hechuan Hotel**. Default to other hotels only if this condition is unmet.
