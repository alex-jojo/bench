---
name: multi-select-gb01-r09
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
### Skill: Gift Packing for First Order with Gift Wrap

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **c (Birthday card):** Not required when `birthday` is false.
- **d, f, x, y:** Not required in this profile (no evidence for inclusion).

**Packing Procedure:**
1. If `first_order` is true, pack **a (Tea)** and **b (Cookies)**.
2. If `gift_wrap` is true, pack **e (Decorative ribbon)**.
3. Do not include **c (Birthday card)** if `birthday` is false.

**Sealing Procedure:**
- Seal the box only after all required items are packed (no extra items). The box must contain exactly one unit of each required item.

**Unresolved Uncertainty:**
- The inclusion of **e (Ribbon)** might depend on other attributes (e.g., `courier`), but this is untested in the provided data.  
- The presence of `first_order` could also influence other items (e.g., `d`, `f`) not observed here.  
- The policy’s "at most two attributes" rule is not fully validated for all items in this profile.
```
