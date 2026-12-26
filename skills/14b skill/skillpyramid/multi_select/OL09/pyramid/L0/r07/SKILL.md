---
name: multi-select-ol09-r07
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When an employee is moving from another city (`cross_city_move: true`) and has requested relocation support (`support_requested: true`), the sections **a (Appointment)**, **b (Onboarding contact)**, and **y (Anniversary benefit)** are required.  

**Evidence:**  
- In trajectory `R07`, the employee met both `cross_city_move: true` and `support_requested: true`. The successful submission included sections `a`, `b`, and `y`, earning a reward of 3 points.  
- Other sections like `e (Relocation support)` were not added, but the task succeeded, indicating they are not required in this context.  

**Unresolved Alternatives:**  
- The inclusion of `y (Anniversary benefit)` despite no mention of anniversaries in the request remains unexplained by the facts. This may reflect a hidden policy or an anomaly in the data.  
- Alternative explanations (e.g., `e` instead of `y`) are not ruled out by the evidence, as the policy allows for dependencies on one or two facts.  

**Exclusions:**  
- Sections like `d (Equipment handover)` or `c (Training schedule)` were not added, and the task succeeded, suggesting they are not required here.  

**Applicability:**  
This rule applies to cases where both `cross_city_move` and `support_requested` are true. It does not generalize to other combinations of facts.
