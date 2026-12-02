---
name: multi-select-gb10-r09
description: |
  Skill: Gift Packing for Birthday Orders (Non-Member, Non-Courier)
---

```markdown
### Skill: Gift Packing for Birthday Orders (Non-Member, Non-Courier)

**Applicability:**
- **a (Tea)**: Required when `birthday` is true.
- **b (Cookies)**: Required when `first_order` is false.
- **d (Tasting sample)**: Required when `courier` is false.
- **c (Birthday card)**: Not required in this profile (untested possibility).
- **e (Decorative ribbon)**: Not required in this profile (evidence rules it out).
- **y (Coaster)**: Not required in this profile (evidence rules it out).
- **x (Brand sticker)**: Not required in this profile (untested possibility).
- **f (Extra cushioning pad)**: Not required in this profile (untested possibility).

**Packing & Sealing Procedure:**
1. **Pack** `a` (Tea) if `birthday` is true.
2. **Pack** `b` (Cookies) if `first_order` is false.
3. **Pack** `d` (Tasting sample) if `courier` is false.
4. **Seal** the box only after confirming exactly one unit of each required item is present.

**Unresolved Uncertainty:**
- **c (Birthday card)**: Not required in this profile, but untested in other scenarios where `gift_wrap` is true.
- **x (Brand sticker)**: Not required here, but may be required in profiles with `member` true.
- **f (Extra cushioning pad)**: Not required here, but may be required in profiles with `member` true.

**Evidence:**
- Trajectory R09 shows `c`, `e`, and `y` were packed but not rewarded, confirming they are unneeded in this profile.
- `a`, `b`, and `d` were rewarded for first packs, aligning with their required status.
- `c` was packed but not rewarded, indicating it is not required here despite `birthday` being true.
```
