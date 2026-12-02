---
name: multi-select-gb03-r20
description: |
  Skill: Pack and Seal Gift Box for First Order Member with No Gift Wrap
---

```markdown
### Skill: Pack and Seal Gift Box for First Order Member with No Gift Wrap

**Applicability:**
- **a (Tea):** Required when `first_order` is true and `member` is true.
- **b (Cookies):** Required when `first_order` is true and `member` is true.
- **d (Tasting sample):** Required when `first_order` is true and `member` is true.
- **c (Birthday card):** Never required when `birthday` is false.
- **e (Decorative ribbon):** Never required in this profile (untested possibility).
- **f (Extra cushioning pad):** Never required in this profile (untested possibility).
- **x (Brand sticker):** Never required in this profile (untested possibility).
- **y (Coaster):** Never required in this profile (untested possibility).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `d` if the order attributes are: `first_order` true, `member` true, `birthday` false, `gift_wrap` false, and `courier` false.
2. **Seal** the box only after confirming the box contains exactly one unit of each required item (`a`, `b`, `d`) and no others.

**Unresolved Uncertainty:**
- **e (Decorative ribbon):** Not included in this profile, but could be required in other scenarios (e.g., if `gift_wrap` is true).
- **x (Brand sticker):** Not included here, but may be required for `member` status in other cases.
- **y (Coaster):** Not included, but could be required for `courier` delivery (untested).

**Evidence:**
- **Trajectory R20** (successful): Box contains `a`, `b`, `d` when `first_order` and `member` are true, `birthday` is false, and `gift_wrap` is false. This confirms the inclusion of `a`, `b`, `d` under these conditions. Other items (`c`, `e`, `f`, `x`, `y`) are excluded, ruling out their necessity in this profile.
```
