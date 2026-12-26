# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Each item has strict inclusion conditions based on order attributes:

| Item | Condition | Evidence |
|------|---------|--------|
| a (Tea) | Required if `gift_wrap=true` **and** (`birthday=true` or `first_order=true`) | Success R01, R03 |
| b (Cookies) | Required if `gift_wrap=true` **and** (`birthday=true` or `first_order=true`) | Success R01, R03 |
| c (Birthday card) | Required only if `birthday=true` **and** `gift_wrap=true` | Failure R02 (packed when birthday=false), R04 (omitted when gift_wrap=false) |
| d (Tasting sample) | Required if `first_order=true` **and** `courier=true` | Failure R02 (omitted when first_order=true), R04 (omitted when courier=false) |
| e (Decorative ribbon) | Required only if `gift_wrap=true` | Failure R02 (packed when gift_wrap=false) |
| f (Extra cushioning pad) | Never required | Failure R02 (invalid extra) |
| x (Brand sticker) | Never required | Failure R02 (packed when gift_wrap=false) |
| y (Coaster) | Required if `first_order=true` | Failure R04 (omitted when first_order=true) |

**Critical rule**: Only pack items that meet their condition. Any unneeded item invalidates the box.

## Procedure

## Procedure
1. Check the order slip for attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`
2. Verify each item against the inclusion rules table before packing.
3. Do not pack items not explicitly required by the order attributes.
4. Confirm no extra items are present before sealing (excess items invalidate the box).
5. For conditional items like c (birthday card) and y (coaster), explicitly check their triggering attributes (birthday, first_order) before packing.
6. Consult [references/applicability-evidence.md](references/applicability-evidence.md) for detailed validation.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Conditions for including shelf items in gift boxes.
---
# Applicability Evidence for Item Inclusion

## Observed Rules

### Item a (Tea)
- Required when `gift_wrap=true` and (`birthday=true` or `first_order=true`)

### Item b (Cookies)
- Required when `gift_wrap=true` and (`birthday=true` or `first_order=true`)

### Item c (Birthday card)
- Required when `birthday=true` and `gift_wrap=true`

### Item d (Tasting sample)
- Required when `first_order=true` and `courier=true`

### Item e (Decorative ribbon)
- Required when `gift_wrap=true`

### Item f (Extra cushioning pad)
- Never required

### Item x (Brand sticker)
- Never required

### Item y (Coaster)
- Required when `first_order=true`

## Validation Notes
- Failure R02: Packed c/x/f when conditions not met
- Failure R04: Omitted d/y when required
- Success R01/R03: Correctly included a/b/c/d/e when conditions met

