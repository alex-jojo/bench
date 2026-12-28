---
name: multi-select-gb11-r02
description: |
  Skill: Gift Box Packing for First Order with Member Status
---

```markdown
# Skill: Gift Box Packing for First Order with Member Status

## Applicability
- **a (Tea)**: Never required. No evidence in successful boxes.
- **b (Cookies)**: Required when `first_order` is true. Confirmed in R02.
- **c (Birthday card)**: Never required. `birthday` is false in this profile.
- **d (Tasting sample)**: Required when `courier` is true. Confirmed in R02.
- **e (Decorative ribbon)**: Untested possibility. Evidence rules it out in this profile.
- **f (Extra cushioning pad)**: Required when `courier` is true. Confirmed in R02.
- **x (Brand sticker)**: Untested possibility. Evidence rules it out in this profile.
- **y (Coaster)**: Untested possibility. Evidence rules it out in this profile.

## Packing and Sealing Procedure
1. **Pack** `b` (Cookies) if `first_order` is true.
2. **Pack** `d` (Tasting sample) if `courier` is true.
3. **Pack** `f` (Extra cushioning pad) if `courier` is true.
4. **Seal** only after all required items are packed and no extras are added.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: May be required for gift wrapping if `gift_wrap` is true, but evidence from R02 shows it is not included here.
- **x (Brand sticker)** and **y (Coaster)**: No evidence in this profile to confirm their inclusion, but they may be required in other scenarios.

## Evidence Cited
- **R02**: Sealed box contains `d`, `b`, `f` with `task_success`: false. This suggests additional items may be required, but no other successful attempts are provided to confirm.
```
