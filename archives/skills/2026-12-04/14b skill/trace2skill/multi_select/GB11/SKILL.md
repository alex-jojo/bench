# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Apply these attribute-based rules:
- **a (Tea)** is always required, **except** when `birthday=true` AND `courier=true` (R4)
- **b (Cookies)** is always required (R17)
- **c (Birthday card)** is required when `birthday=true` and excluded when `gift_wrap=false` (R13)
- **d (Tasting sample)** is required when `first_order=true` (R13)
- **e (Decorative ribbon)** is required when `gift_wrap=true` (R15/R16)
- **f (Extra cushioning pad)** is required when `courier=true` (R12)
- **x (Brand sticker)** is required when `gift_wrap=true` OR `member=false` (R01)
- **y (Coaster)** is never required (R5)

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

### Step-by-Step Verification
1. Parse order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
2. Apply inclusion rules:
   - Always pack **a (Tea)** and **b (Cookies)**, **unless** `birthday=true` AND `courier=true`
   - Include **c (Birthday card)** only if `birthday=true` and `gift_wrap=true`
   - Include **d (Tasting sample)** if `first_order=true`
   - Include **e (Decorative ribbon)** if `gift_wrap=true`
   - Include **f (Extra cushioning pad)** if `courier=true`
   - Include **x (Brand sticker)** if `gift_wrap=true` OR `member=false`
   - Exclude **y (Coaster)** always
3. Double-check for prohibited items (e.g., **c/e** when `gift_wrap=false`)
4. Seal only when all required items are present and no exclusions are violated

Refer to [applicability evidence](references/applicability-evidence.md) for conditional item rules.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Conditional rules for item inclusion based on order attributes
---
# Applicability Evidence for Gift Packing

## Brand Sticker (x) Conditions
- **Required when:** `gift_wrap=true` **OR** `member=false`
- **Example:** In R01, `gift_wrap=false` and `member=true` → **not required**

## Tasting Sample (d) Conditions
- **Required when:** `first_order=true` (confirmed in R13 success)
- **Example:** In R13, `first_order=true` → **required**

## Extra Cushioning Pad (f) Conditions
- **Required when:** `courier=true`
- **Example:** In R12, `courier=true` but f was missing → **required**

## Tea (a) Conditions
- **Required when:** always, **except** when `birthday=true` AND `courier=true` (R4)
- **Example:** In R4, `birthday=true` and `courier=true` → **excluded**

## Birthday Card (c) Conditions
- **Required when:** `birthday=true` AND `gift_wrap=true`
- **Example:** In R13, `gift_wrap=false` → **excluded**

## Decorative Ribbon (e) Conditions
- **Required when:** `gift_wrap=true`
- **Example:** In R15/R16, `gift_wrap=true` → **required**

## Coaster (y) Conditions
- **Never required** under any observed conditions (R5)
- **Example:** In R5, y was unnecessarily included → **excluded**

