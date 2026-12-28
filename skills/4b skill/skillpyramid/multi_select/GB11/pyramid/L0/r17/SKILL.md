---
name: multi-select-gb11-r17
description: |
  Skill: Birthday Occasion Packing
---

```markdown
### Skill: Birthday Occasion Packing
**Applicability:**
- **a (Tea):** Required when `birthday` is true.
- **b (Cookies):** Required when `birthday` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Not required when `birthday` is true.
- **e (Decorative ribbon):** Not required when `birthday` is true.
- **f (Extra cushioning pad):** Not required when `birthday` is true.
- **x (Brand sticker):** Not required when `birthday` is true.
- **y (Coaster):** Not required when `birthday` is true.

**Packing and Sealing Procedure:**
1. **Pack** `b`, `c`, and `a` if `birthday` is true.
2. **Do not pack** `d`, `e`, `f`, `x`, or `y` if `birthday` is true.
3. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `d` (Tasting sample) in the sealed box of R17 (where `birthday` is true) is untested. The evidence rules out `d` as required in this context, but no other trajectories confirm this definitively. Alternative explanations include the possibility of `d` being required in other scenarios not covered by this single trajectory.
```
