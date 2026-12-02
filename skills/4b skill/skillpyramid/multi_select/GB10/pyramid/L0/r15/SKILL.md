---
name: multi-select-gb10-r15
description: |
  Skill: Gift Packing for First Order with Member Status
---

```markdown
### Skill: Gift Packing for First Order with Member Status

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **d (Tasting sample):** Required if `first_order` is true.
- **f (Extra cushioning pad):** Required if `member` is true.
- **x (Brand sticker):** Required if `member` is true (untested in this trajectory).
- **e (Decorative ribbon):** Never required (gift_wrap is false).
- **c (Birthday card):** Never required (birthday is false).
- **y (Coaster):** Never required (no attribute links).

**Packing and Sealing Procedure:**
1. **Pack items** based on `first_order` (a, b, d) and `member` (f, x).
2. **Seal** only after confirming the box contains exactly one unit of each required item (a, b, d, f, x) and no others.

**Unresolved Uncertainty:**
- **x (Brand sticker):** The recorded attempt (R15) failed to include x, but the policy may require it for `member` true. This is untested in this trajectory, as the correct box may include x, but the task_success was false due to missing x. Further evidence is needed to confirm its inclusion.
```
