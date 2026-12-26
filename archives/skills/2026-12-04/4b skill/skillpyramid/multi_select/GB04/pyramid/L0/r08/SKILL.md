---
name: multi-select-gb04-r08
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **c** (Birthday card): Required when `birthday` is true.
- **e** (Decorative ribbon): Required when `gift_wrap` is true.
- **a** (Tea): Unresolved; included in this profile but not determined by attributes.
- **b** (Cookies): Unresolved; included in this profile but not determined by attributes.
- **d**, **f**, **x**, **y**: Never required in this profile.

## Packing and Sealing Procedure
1. **Pack** items based on attributes:
   - If `birthday` is true, pack **c**.
   - If `gift_wrap` is true, pack **e**.
   - **a** and **b** are included in this profile but their inclusion is not determined by the attributes (unresolved).
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

## Unresolved Uncertainty
- **a** and **b** are included in this profile, but their inclusion conditions are not determined by the given attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`). Alternative explanations include:
  - They are part of standard items always included.
  - They are required based on untested factors (e.g., order type, customer preferences).
```
