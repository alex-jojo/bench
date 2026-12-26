# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Apply these attribute-based rules:
- **Tea (a)** and **Cookies (b)**: Required when `first_order` is true OR `courier` is true.
- **Birthday card (c)**: Required when `birthday` is true, **unless overridden** by other conditions (e.g., `first_order` and `courier` both true).
- **Tasting sample (d)**: **Never required** when `first_order` is true AND `member` is true; otherwise, not required.
- **Decorative ribbon (e)**: Required when `gift_wrap` is true.
- **Extra cushioning pad (f)**: Required when `courier` is true OR (`first_order` is true AND `member` is true).
- **Brand sticker (x)**: Required when `member` is true OR (`first_order` is true AND `member` is false).
- **Coaster (y)**: **Never required**.

### Exceptions & Overrides
- When `birthday=true`, `first_order=true`, and `courier=true`, include **a, b, c, f** (confirmed in R18).
- When `first_order=true` and `member=true`, exclude **d** (confirmed in R09).

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: `birthday`, `gift_wrap`, `courier`, `member`, and `first_order`.
2. Apply inclusion rules above to determine required items.
3. Pack **only** items explicitly required by matching conditions (no assumptions).
4. Validate box contents against rules:
   - Confirm **a, b** are included if `first_order` or `courier` is true.
   - Ensure **c** is included only when `birthday` is true and not overridden.
   - Exclude **d** if `first_order` and `member` are both true.
   - Verify **e** is present if `gift_wrap` is true.
   - Confirm **f** is included if `courier` is true or (`first_order` and `member` are true).
5. Seal only when all required items are present and no unneeded items are included.

## Validation Checklist
- [ ] Check `first_order`/`courier` → include a, b
- [ ] Check `birthday` → include c (unless overridden)
- [ ] Check `gift_wrap` → include e
- [ ] Check `courier`/`first_order`+`member` → include f
- [ ] Exclude d if `first_order` and `member` are both true
- [ ] See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed examples.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Evidence-based conditions for item inclusion
---
# Applicability Evidence

## Key Examples
### R09 (first_order=true, member=true, courier=true)
- **Required**: a (Tea), b (Cookies), f (Extra cushioning pad)
- **Excluded**: d (Tasting sample) due to `first_order` and `member` both true.

### R18 (birthday=true, first_order=true, courier=true)
- **Required**: a, b, c, f
- **Excluded**: d (Tasting sample)

### R04 (member=true, first_order=true)
- **Required**: a, b, d (Tasting sample) due to `member` being true.

## Validation Rules
- Always exclude d when `first_order` and `member` are both true.
- Include c only when `birthday` is true and not overridden by other conditions.
- Validate f inclusion based on `courier` or (`first_order` and `member`).

