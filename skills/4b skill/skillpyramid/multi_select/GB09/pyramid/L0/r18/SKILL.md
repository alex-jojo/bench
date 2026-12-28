---
name: multi-select-gb09-r18
description: |
  Gift Packing Skill for Profile-21
---

```markdown
# Gift Packing Skill for Profile-21

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **c (Birthday card)**: Unresolved — not included in this case despite `birthday` being true.
- **d, e, x, y**: Not required in this profile.

## Packing and Sealing Procedure
1. **Pack** `a` if `first_order` is true.
2. **Pack** `b` if `first_order` is true.
3. **Pack** `f` if `courier` is true.
4. **Seal** when the box contains exactly the required items (a, b, f) and no others.

## Unresolved Uncertainty
- The inclusion of `c (Birthday card)` is uncertain. In this profile, `birthday` is true but `c` is not packed. This could be due to `gift_wrap` being false (not required here), or other untested conditions. No evidence confirms or rules out `c`'s inclusion in this profile.

## Cited Evidence
- **R18**: Successful sealing with `a`, `b`, `f` when `first_order` and `courier` are true. `c` is absent despite `birthday` being true. No other items are packed.
```
