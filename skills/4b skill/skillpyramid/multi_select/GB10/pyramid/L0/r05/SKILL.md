---
name: multi-select-gb10-r05
description: |
  Skill: Birthday + Member Order Packing
---

```markdown
### Skill: Birthday + Member Order Packing

**Applicability:**
- **a (Tea):** Required if `birthday` is true and `member` is true.
- **b (Cookies):** Required if `birthday` is true and `member` is true.
- **d (Tasting sample):** Required if `birthday` is true and `member` is true.
- **c (Birthday card):** Not required in this case (evidence rules out inclusion when `gift_wrap` is false).
- **e, f, x, y:** Not required in this case.

**Packing and Sealing Procedure:**
1. **Pack** `a`, `b`, and `d` if the order has `birthday: true`, `member: true`, and `gift_wrap: false`.
2. **Seal** the box only after confirming the box contains exactly one unit of each required item (a, b, d) and no others.

**Unresolved Uncertainty:**
- The inclusion of `d (Tasting sample)` is untested in non-birthday orders. 
- The requirement for `c (Birthday card)` remains unresolved when `gift_wrap` is false, as no evidence confirms its necessity in such cases.
```
