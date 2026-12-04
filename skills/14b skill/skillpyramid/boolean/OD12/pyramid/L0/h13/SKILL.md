---
name: OD-od12-h13
description: |
  Provisional Skill for Promotion Selection
---

```markdown
# Provisional Skill for Promotion Selection

**Observations from H13:**
- The customer is a **Member** (b = true).
- The submitted label **"CNY 20 off"** was correct.
- The first true condition evaluated must have been **b** (membership status), as other conditions (e.g., a, f) did not override it.

**Rule Established:**
- If **b (member)** is true, the promotion **"CNY 20 off"** is applied **before** other conditions (e.g., first order, weekend, etc.).

**Unresolved Alternatives:**
- The order of conditions is critical. If **b** were not the first condition, the result might differ.
- The exact structure of the three conditions is unknown, but **b** appears to be a high-priority trigger for "CNY 20 off".

**Instance-Specific Guidance:**
- For future cases, prioritize **b (member)** as the first condition to evaluate. If true, apply **"CNY 20 off"** immediately.
- If **b** is false, proceed to evaluate subsequent conditions (e.g., a, d, f, etc.) in order.
```
