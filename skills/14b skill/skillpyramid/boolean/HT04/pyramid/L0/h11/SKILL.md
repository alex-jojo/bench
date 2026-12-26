---
name: HT-ht04-h11
description: |
  **Skill for Instance H11**
---

**Skill for Instance H11**  
When the booking covers at least three consecutive nights (**c = true**) and the local hotel arrival is at or after 22:00 on the check-in date (**d = true**), **Condition 1** is triggered. This combination (c AND d) is true here, and the default hotel is **Qinglan Hotel**. However, the submitted label "Hechuan Hotel" was incorrect, indicating that the actual mapping for Condition 1 likely assigns **Qinglan Hotel** instead.  

**Unresolved Alternatives**:  
- The conditions for **Condition 2** (e.g., e AND f) or **Condition 3** (e.g., b) may also apply, but they are not tested here due to the order of evaluation.  
- The exact mapping between conditions and hotels remains ambiguous without additional data.  

**Instance-Specific Guidance**:  
Prioritize **Condition 1** (c AND d) when applicable, defaulting to **Qinglan Hotel**. Avoid assumptions about other conditions unless explicitly triggered.
