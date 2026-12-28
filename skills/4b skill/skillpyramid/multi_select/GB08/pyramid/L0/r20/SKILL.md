---
name: multi-select-gb08-r20
description: |
  Skill: Pack and Seal Based on Order Attributes
---

```markdown
### Skill: Pack and Seal Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Not required (birthday is false).
- **d (Tasting sample):** Not required (no attribute links).
- **e (Decorative ribbon):** Not required (gift_wrap is false).
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Not required (member is true but no explicit rule).
- **y (Coaster):** Not required (no attribute links).

**Packing and Sealing Procedure:**
1. **Pack** `a` if `first_order` is true.
2. **Pack** `b` if `first_order` is true.
3. **Pack** `f` if `courier` is true.
4. **Seal** the box only after all required items are packed (no extra items).

**Unresolved Uncertainty:**
- **x (Brand sticker):** No evidence links `member` to `x`. Could be required in other profiles but not in this case.
- **d (Tasting sample):** No attribute rules its inclusion, but it may be required in other scenarios.
- **y (Coaster):** No attribute rules its inclusion, but it may be required in other scenarios.

**Citation:**
- Trajectory R20 (step 3): `a`, `b`, and `f` were packed for `first_order: true` and `courier: true`, leading to a successful seal. This supports the inclusion of `a`, `b`, and `f` under these conditions. No evidence rules out `x` or `y` in this profile.
```
