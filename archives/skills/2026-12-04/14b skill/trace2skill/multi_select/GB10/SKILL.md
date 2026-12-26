# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

### Explicit Inclusion Rules
- **a (Tea):** Required if `gift_wrap: true` or `member: true` (R03, R08).
- **b (Cookies):** Always required (R02, R08).
- **c (Birthday card):** Required if `birthday: true` (R03, R05).
- **d (Tasting sample):** Required if `birthday: true` or `first_order: true` (R05, R08).
- **e (Decorative ribbon):** Required if `gift_wrap: true` (R05, R14).
- **f (Extra cushioning pad):** Required if `courier: true` or `gift_wrap: true` (R08, R14).
- **x (Brand sticker):** Required if `member: true` OR `first_order: false` (R07).
- **y (Coaster):** Never required (R11).

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

### Validation Steps
1. Verify order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. Apply rules:
   - If `gift_wrap: true`, include **e (Decorative ribbon)**, **f (Extra cushioning pad)**, and **a (Tea)**.
   - If `member: true`, include **a (Tea)** and **b (Cookies)**.
   - If `birthday: true`, include **c (Birthday card)** and **d (Tasting sample)**.
   - If `first_order: true`, include **d (Tasting sample)**.
   - If `courier: true`, include **f (Extra cushioning pad)**.
3. Exclude **y (Coaster)** and **x (Brand sticker)** unless explicitly required by attributes.
4. Seal only when all required items are present and no extras are included. For unresolved conditions, consult [applicability-evidence.md](references/applicability-evidence.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Evidence for conditional item inclusion based on order attributes.
---
# Applicability Evidence for Gift Packing

## Key Rule Verifications

**R03 (Gift Wrap Essentials):**
- **Condition**: `gift_wrap: true`
- **Required Items**: e (Decorative ribbon), f (Extra cushioning pad), a (Tea)
- **Rationale**: Ensures gift wrap compliance (R14).

**R05 (Birthday Perks):**
- **Condition**: `birthday: true`
- **Required Items**: c (Birthday card), d (Tasting sample)
- **Rationale**: Standard birthday inclusions.

**R07 (Member Sticker Rule):**
- **Condition**: `member: true` OR `first_order: false`
- **Required Items**: x (Brand sticker)
- **Rationale**: Member engagement strategy (R01).

**R08 (Member & Gift Wrap):**
- **Condition**: `member: true` AND `gift_wrap: true`
- **Required Items**: a (Tea), b (Cookies), e (Ribbon), f (Cushioning)
- **Rationale**: Combines member benefits with gift wrap essentials.

**R11 (Coaster Exclusion):**
- **Condition**: All scenarios
- **Excluded Item**: y (Coaster)
- **Rationale**: Never required by policy.

