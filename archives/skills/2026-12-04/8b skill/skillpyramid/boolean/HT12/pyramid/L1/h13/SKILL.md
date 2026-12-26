---
name: HT-ht12-h13
description: |
  Skill Induction for H13 with condition evaluation reuse
---

```markdown
## Skill Induction for H13

**Observations:**
- **Condition a (meeting before 09:00):** False (meeting starts at 09:30).
- **Condition b (train intercity leg):** True (lead guest uses a high-speed train).
- **Condition c (three consecutive nights):** False (stay is two nights).
- **Condition d (arrival after 22:00):** True (arrival at 22:30).
- **Condition e (first visit):** True.
- **Condition f (multiple travelers):** True.

**Condition Evaluation:**
- [reuse skill: condition-priority-enforcement | when: conditions a, b, c are evaluated | provides: ordered condition-checking priority]
- The first true condition is **b (train arrival)**, which maps to **Yunbo Hotel**. The submitted label **Qinglan Hotel** is incorrect.

**Unresolved Alternatives:**
- The mapping between conditions and hotels (e.g., b → Yunbo) is inferred but not explicitly defined in the task. Other mappings (e.g., d → Qinglan) could also be plausible, but the evidence rules out the submitted label. 

**Instance-Specific Guidance:**
- When **b (train arrival)** is true and **a, c** are false, **Yunbo Hotel** is the correct choice. Prior submissions (e.g., H13) suggest this mapping. 
- **Qinglan Hotel** should not be selected in this scenario due to the train arrival condition. 
```
