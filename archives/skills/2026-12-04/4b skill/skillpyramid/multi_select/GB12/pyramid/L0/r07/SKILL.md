---
name: multi-select-gb12-r07
description: |
  Skill: Gift Packing for First Order (No Gift Wrap, No Courier)
---

```markdown
### Skill: Gift Packing for First Order (No Gift Wrap, No Courier)
**Applicability:**
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **x (Brand sticker)**: Not required in this profile (untested possibility).
- **c (Birthday card)**: Never required (evidence rules it out).
- **e (Decorative ribbon)**: Never required (evidence rules it out).
- **f (Extra cushioning pad)**: Never required (evidence rules it out).
- **y (Coaster)**: Never required (evidence rules it out).

**Packing and Sealing Procedure:**
1. Pack `a`, `b`, and `d` if `first_order` is true.
2. Avoid packing `x` in this profile.
3. Seal only after exactly one unit of each required item is packed.

**Unresolved Uncertainty:**
- **x (Brand sticker)**: Untested in this profile. Evidence from R07 shows packing `x` resulted in a failed seal, but no other trajectories confirm its inclusion or exclusion. It may depend on additional attributes not captured here.
```
