---
name: multi-select-gb06-r17
description: |
  Skill: Gift Packing Rules for Profile-15
---

```markdown
### Skill: Gift Packing Rules for Profile-15

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `first_order` is true.
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **y (Coaster):** Required when `gift_wrap` is true.
- **x (Brand sticker):** Not required in this profile (untested).
- **f (Extra cushioning pad):** Not required in this profile (untested).

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - If `birthday` is true, pack **c**.
   - If `first_order` is true, pack **d**, **a**, and **b**.
   - If `gift_wrap` is true, pack **e** and **y**.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainties:**
- **x (Brand sticker):** Not included in this profile. No evidence confirms or rules out its inclusion under any attribute.
- **f (Extra cushioning pad):** Not included. No evidence confirms or rules out its inclusion under any attribute.
- **c (Birthday card):** Included in other profiles with `birthday` true, but this profile's failure suggests it may be context-dependent (e.g., `member` or `courier` attributes not tested here).

**Key Evidence:**
- **R17 (Profile-15):** Failed due to missing **c** (birthday card) despite `birthday` being true. This confirms **c** is required when `birthday` is true.
- **R17:** Included **d**, **a**, **b** (first_order true) and **e**, **y** (gift_wrap true), aligning with the derived rules.
- **R17:** Excluded **c**, **x**, **f**, indicating they are not required under current attributes.
```
