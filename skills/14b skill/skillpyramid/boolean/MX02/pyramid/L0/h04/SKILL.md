---
name: MX-mx02-h04
description: |
  Provisional Skill for Priority Assignment
---

```markdown
### Provisional Skill for Priority Assignment

**Observation:**  
In this case, the email contains a deadline (d is true) but no service failure (a), business impact (b), workaround absence (c), executive sender (e), or urgent request (f). The submitted label P1 was incorrect, indicating that a deadline alone does not justify P1 unless combined with other urgent factors (e.g., a, b, c, e, or f).

**Key Rule:**  
If **d** (deadline) is true **and** **none of a, b, c, e, or f** are true, the priority defaults to **P3**. A deadline alone does not elevate priority unless paired with an urgent factor (e.g., service failure, business impact, or executive request).

**Unresolved Alternatives:**  
- It’s unclear if deadlines farther in the future (e.g., >1 week) might lower priority further, but this case does not test that.  
- The exact thresholds for "usual schedule" (f) or "workaround availability" (c) are not defined here.  

**Instance-Specific Guidance:**  
- **Always check for a, b, c, e, or f** when d is true. If none are present, default to **P3**.  
- A deadline (d) only justifies higher priority (P0–P1) if paired with at least one of the urgent factors (a, b, c, e, or f).  

**Supporting Trajectory ID:** H04  
```
