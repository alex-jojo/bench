---
name: multi-select-gb11-r15
description: |
  Skill: Gift Packing for Birthday and Gift Wrap Orders
---

```markdown
### Skill: Gift Packing for Birthday and Gift Wrap Orders

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **a (Tea):** Not required by any attribute in this profile.
- **b (Cookies):** Not required by any attribute in this profile.
- **d (Tasting sample):** Never required.
- **f (Extra cushioning pad):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** `c` (Birthday card) if `birthday` is true.
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Do not pack** `a`, `b`, `d`, `f`, `x`, or `y` based on the given attributes.
4. **Seal** the box only after exactly one unit of each required item is packed (i.e., `c` and `e` in this profile).

**Unresolved Uncertainty:**
- The inclusion of `a` (Tea) and `b` (Cookies) in the successful box (`R15`) is not explained by the order attributes. These items may be required in other profiles or based on unobserved attributes. The policy allows for optional items, but their inclusion here is not tied to the provided attributes.
- The absence of `x` (Brand sticker) in the successful box despite `courier` being true suggests that `x` is not required in this profile, though it may be required in others.

**Citation:**
- **R15:** The successful box includes `c`, `e`, `a`, and `b` under `birthday` = true and `gift_wrap` = true. This implies that `a` and `b` may be required in other scenarios or based on untested attributes. The policy is fixed, but the inclusion of `a` and `b` here is not tied to the provided attributes.
```
