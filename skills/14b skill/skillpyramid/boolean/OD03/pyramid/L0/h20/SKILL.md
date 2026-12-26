---
name: OD-od03-h20
description: |
  **Skill:**
---

```markdown
**Skill:**  
If the order includes a store-brand item (`e`) **AND** was placed on a weekend (`f`), the promotion is **"No promotion"**, overriding the default. This is supported by trajectory H20, where `e` and `f` were true, but the submitted "Free shipping" was incorrect. Other combinations (e.g., `d` and `e`) may not trigger promotions if `e` and `f` are true. Unresolved: Whether `e` and `f` always override other conditions or if exceptions exist.
```
