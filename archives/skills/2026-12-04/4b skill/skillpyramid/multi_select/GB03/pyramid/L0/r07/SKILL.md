---
name: multi-select-gb03-r07
description: |
  Provisional Skill: Gift Box Packing Rules
---

```markdown
# Provisional Skill: Gift Box Packing Rules

## Applicability
- **a (Tea)**: Required when `member` is true (confirmed in R07).
- **b (Cookies)**: Required when `member` is true (confirmed in R07).
- **c (Birthday card)**: **Not required** when `birthday` is false (R07 shows c was packed but unrewarded).
- **d (Tasting sample)**: Required when `gift_wrap` is false (R07 includes d in the box).
- **e (Decorative ribbon)**: **Not required** (not packed in R07).
- **f (Extra cushioning pad)**: **Not required** (not packed in R07).
- **x (Brand sticker)**: **Unverified** (member is true, but x not packed in R07; could be required but untested).
- **y (Coaster)**: **Not required** (not packed in R07).

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, and `d` when `member` is true and `gift_wrap` is false.
2. **Do not pack** `c` if `birthday` is false.
3. **Seal** only after confirming the box contains exactly one unit of each required item (no extras).

## Unresolved Uncertainty
- **x (Brand sticker)**: May be required for members (R07 has `member`=true but x not packed), but this is untested. Further trajectories are needed to confirm.
- **y (Coaster)**: No evidence supports its inclusion in any profile.

## Cited Evidence
- **R07**: The box included `a`, `b`, `d`, and `c` (unrewarded for `c`), leading to `task_success`=false. This rules out `c` as required when `birthday`=false. `x` was not packed despite `member`=true, suggesting it may be conditionally required but untested.
```
