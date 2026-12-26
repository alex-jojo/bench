# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a (Tea): required when member and first_order are both true
b (Cookies): required when member and first_order are both true
c (Birthday card): required when birthday is true
d (Tasting sample): required when courier is true
e (Decorative ribbon): required when courier and gift_wrap are both true
f (Extra cushioning pad): required when gift_wrap is true
x (Brand sticker): required when member is true
y (Coaster): required when birthday is true
Items are not required unless explicitly stated above.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: member, first_order, birthday, courier, and gift_wrap
2. Pack items based on inclusion rules
3. Seal the box only when it contains exactly one unit of each required item and no extras

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

## Applicability Evidence

### Item a (Tea)
- Required when member and first_order are both true (R08)

### Item b (Cookies)
- Required when member and first_order are both true (R08)

### Item c (Birthday card)
- Required when birthday is true (R08)
- Excluded when birthday is false (R08)

### Item d (Tasting sample)
- Required when courier is true (R08)

### Item e (Decorative ribbon)
- Required when courier and gift_wrap are both true (R08)

### Item f (Extra cushioning pad)
- Required when gift_wrap is true (R08)

### Item x (Brand sticker)
- Required when member is true (R08)

### Item y (Coaster)
- Required when birthday is true (R08)

