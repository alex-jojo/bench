---
name: HT-ht01-h14
description: |
  Select Qinglan Hotel when the lead guest's first visit condition (e) is true
---

[reuse skill: condition-evaluation-priority | when: e is true | provides: priority condition evaluation]

If the lead guest is visiting the city for the first time (e = true), select **Qinglan Hotel**.  

**Supporting Trajectory:**  
Observation H14 confirms this when e is true (first visit), and the correct label is Qinglan Hotel. Other conditions (a, b, c, d, f) are false, making e the first true condition. This rules out alternative mappings for e and establishes a direct link between e and Qinglan Hotel in this context.  

**Unresolved Alternative:**  
If multiple conditions (e.g., e and another) are true, the priority order of conditions could affect the outcome. However, this example only tests e, leaving such scenarios untested.  

**Guidance:**  
Prioritize e (first visit) as the decisive factor for Qinglan Hotel. Verify other conditions only if e is false.
