---
name: OD-od01-h18
description: |
  Provisional Skill for Instance H18
---

```markdown
### Provisional Skill for Instance H18

**Observations:**
- The order includes a store-brand item (e = true) and was placed on Saturday (f = true).
- The submitted label "CNY 20 off" was incorrect, indicating a higher-priority condition was met.

**Condition Inference:**
- The combination of **e AND f** (store-brand item + weekend order) likely maps to **"Free shipping"**.
- This condition takes precedence over **d** (subtotal ≥ CNY 200), which was previously assumed to trigger "CNY 20 off".

**Unresolved Alternatives:**
- Alternative mappings for **d** (e.g., "Double points") remain untested.
- The role of **c** (order channel) and **b** (membership status) in other conditions is unclear.

**Instance-Specific Guidance:**
- Prioritize **e AND f** for "Free shipping" when both are true.
- Avoid assuming **d** alone triggers "CNY 20 off" if a higher-priority condition exists.
```
