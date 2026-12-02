---
name: multi-select-gb06-r08
description: |
  Skill: Gift Box Packing Rules for Profile-28
---

```markdown
### Skill: Gift Box Packing Rules for Profile-28

**Applicability:**
- **e** (Decorative ribbon): Required when `gift_wrap` is true.
- **f** (Extra cushioning pad): Required when `gift_wrap` is true.
- **x** (Brand sticker): Required when `courier` is true.
- **b** (Cookies): Not required in this profile (tested as unneeded in R08).
- **d** (Tasting sample): Untested possibility (included in R08 but not required).
- **c** (Birthday card): Not required (birthday is false).
- **a** (Tea), **y** (Coaster): Not required (no attributes indicate need).

**Packing and Sealing Procedure:**
1. Pack **e** and **f** if `gift_wrap` is true.
2. Pack **x** if `courier` is true.
3. Avoid packing **b**, **d**, **a**, **c**, or **y** unless explicitly required by other attributes (not applicable here).
4. Seal only after confirming the box contains exactly the required items (no extras).

**Unresolved Uncertainty:**
- **d** (Tasting sample) may be required in other profiles but is untested here. Its inclusion in R08 (a failed attempt) suggests it is not required for this profile.
- **y** (Coaster) is not required in this profile, but its applicability in other contexts remains untested.
```
