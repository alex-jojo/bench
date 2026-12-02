---
name: multi-select-gb10-r06
description: |
  Skill: Gift Box Packing for Gift Wrap and Courier Delivery
---

```markdown
### Skill: Gift Box Packing for Gift Wrap and Courier Delivery

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true and `courier` is true.
- **b (Cookies):** Required when `gift_wrap` is true and `courier` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true and `courier` is true.
- **c (Birthday card):** Never required (birthday is false).
- **d (Tasting sample):** Never required (no attribute links).
- **e (Decorative ribbon):** Untested possibility (not included in successful box for this profile).
- **x (Brand sticker):** Untested possibility (not included in successful box for this profile).
- **y (Coaster):** Untested possibility (not included in successful box for this profile).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `f` if `gift_wrap` is true and `courier` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **e, x, y** may be required in other profiles not tested here. For example, `e` (ribbon) could be needed for gift wrap, but this case did not include it. Similarly, `x` and `y` might be relevant for member status or first_order, but these attributes are false in this profile.

**Evidence:**
- **Trajectory R06 (successful):** `gift_wrap` and `courier` are true. Box contains `a`, `b`, `f` (no other items). No rewards for `e`, `x`, or `y`, indicating they are unneeded here.
- **Trajectory R06 (failed):** No conflicting evidence for other items. The successful box confirms `a`, `b`, `f` are required under these conditions.

**Policy Note:** This rule is provisional. Other profiles (e.g., `birthday` true, `member` true) may require additional items not tested here.
```
