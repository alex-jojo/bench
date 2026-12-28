---
name: multi-select-gb04-r13
description: |
  Skill: Gift Packing for Birthday Orders with Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday Orders with Courier Delivery

#### Applicability:
- **a (Tea)**: Required when `birthday` is true.
- **b (Cookies)**: Required when `birthday` is true.
- **x (Brand sticker)**: Required when `courier` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **y (Coaster)**: Required when `courier` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **c (Birthday card)**: **Unresolved** — Not included in this profile but may be required when `gift_wrap` is true (untested).

#### Packing and Sealing Procedure:
1. **Pack** items `a`, `b`, `x`, `f`, `y`, and `d` based on the order attributes.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

#### Unresolved Uncertainty:
- **c (Birthday card)** is not included in this profile (`birthday`: true, `gift_wrap`: false). Evidence rules out its inclusion here, but its requirement for `birthday` true remains untested.  
- **d (Tasting sample)** and **y (Coaster)** are included for `courier` true, but their necessity for other delivery types (e.g., pickup) is unverified.

#### Cited Evidence:
- **R13**: `birthday`: true, `courier`: true, `gift_wrap`: false → Box includes `a`, `b`, `x`, `f`, `y`, `d` (no `c`). Task success is false, indicating potential missing items (e.g., `c`) in this profile.  
- **R13**: `gift_wrap`: false → `c` is not included, ruling out its necessity for `birthday` true without `gift_wrap`.
```
