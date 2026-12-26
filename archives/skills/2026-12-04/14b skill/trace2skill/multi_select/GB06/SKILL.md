# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

### Mandatory Items
- `a` (Tea): Always required
- `b` (Cookies): Always required

### Conditional Items
- `c` (Birthday card): Include if `birthday: true`
- `d` (Tasting sample): Include if `first_order: true`
- `e` (Decorative ribbon): Include if `gift_wrap: true`
- `f` (Extra cushioning pad): Include if `courier: true`
- `y` (Coaster): Include if `member: true` AND `first_order: false`

### Exclusions
- `x` (Brand sticker): Never required (membership or first_order alone do not justify inclusion)

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify order attributes (birthday, member, first_order, gift_wrap, courier)
2. Cross-check required items against the inclusion rules above
3. Pack only items that meet their specific conditions
4. Seal the box only when all required items are included and no unneeded items are present

**Verification Focus**:
- If `gift_wrap: true`, ensure item e (decorative ribbon) is included
- If `courier: true`, ensure item f (extra cushioning pad) is included
- Confirm item c (birthday card) is only included when `birthday: true`
- Confirm item y (coaster) is only included when `member: true` AND `first_order: false`


## References

For detailed applicability evidence, see [references/applicability-evidence.md](references/applicability-evidence.md)

## File references/applicability-evidence.md

```markdown
# Applicability Evidence

## Mandatory Items
- Tea (a) and Cookies (b) are required for all orders (R15 success memory)

## Conditional Items
- Birthday card (c): Required only when `birthday: true` (R15 failure cause)
- Decorative ribbon (e): Required if `gift_wrap: true` (R15 failure memory)
- Extra cushioning pad (f): Required for courier delivery (R12/R16 failure analysis)
- Tasting sample (d): Required for first orders (inferred from R15's `first_order: false` profile)
- Coaster (y): Required for non-first orders with membership (R15 profile)

## Exclusions
- Brand sticker (x): Not required even for members (R15 failure cause)
```

