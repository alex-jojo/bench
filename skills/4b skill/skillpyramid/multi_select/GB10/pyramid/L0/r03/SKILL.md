---
name: multi-select-gb10-r03
description: |
  Skill: Gift Packing Policy for Birthday and Gift Wrap
---

```markdown
### Skill: Gift Packing Policy for Birthday and Gift Wrap

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **d (Tasting sample):** Not required based on current attributes.
- **e (Decorative ribbon):** Not required based on current attributes.
- **x (Brand sticker):** Not required based on current attributes.
- **y (Coaster):** Not required based on current attributes.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `c`, and `f` if `gift_wrap` is true and `birthday` is true.
2. **Seal** the box only after all required items are packed (exactly one unit of each required item).

**Unresolved Uncertainty:**
- Items `d`, `e`, `x`, and `y` may be required in other scenarios (e.g., if `member` is true or `courier` is true), but no evidence in this trajectory confirms their inclusion. The policy allows for up to two attributes to determine inclusion, but this trajectory does not provide sufficient data to confirm their applicability. 

**Evidence:**
- Trajectory `R03` confirms that `a`, `b`, `c`, and `f` are packed when `birthday` and `gift_wrap` are true. Other items are not included in the final sealed box, ruling out their necessity in this profile.
```
