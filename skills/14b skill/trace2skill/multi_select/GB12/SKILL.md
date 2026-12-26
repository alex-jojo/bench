# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

**Explicit Inclusion Rules**:
- **a (Tea)**: Required when `birthday` is true (rewarded in R04 when birthday: true). Excluded when `first_order` is true (Profile-23).
- **b (Cookies)**: Required when `birthday` is true (rewarded in R04 when birthday: true). Excluded when `first_order` and `gift_wrap` are both true (R12).
- **c (Birthday card)**: Required when `birthday` is true and `first_order` is false (evidenced in R10, R11). Excluded when `first_order` is true (Profile-23).
- **d (Tasting sample)**: Required when `first_order` is true (evidenced in R13). Also included when `gift_wrap` is true (R14).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (evidenced in R14).
- **f (Extra cushioning pad)**: Required when `courier` is true (evidenced in R10).
- **x (Brand sticker)**: Required when `member` is true (evidenced in R15).
- **y (Coaster)**: Never required (no evidence found).

Verify order attributes against these rules before packing.

## Procedure

1. Verify order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`).
2. Cross-reference with item inclusion rules to determine required items:
   - Include `a`/`b`/`c` when `birthday` is true (exclude `c` if `first_order` is true).
   - Include `d` when `first_order` is true (also include if `gift_wrap` is true).
   - Include `e` when `gift_wrap` is true.
   - Include `f` when `courier` is true.
   - Include `x` when `member` is true.
   - Exclude `b` if `first_order` and `gift_wrap` are both true.
   - Exclude `y`.
3. Pack each required item exactly once (duplicates are invalid).
4. Avoid packing items that do not meet their required conditions.
5. Seal the box only when all required items are included and no extras are present.
6. Consult [applicability-evidence.md](references/applicability-evidence.md) for detailed conditions.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed conditions for item inclusion based on order attributes.
---
# Applicability Evidence for Item Inclusion

## Confirmed Rules

### Item a (Tea)
- **Included** when `birthday` is true (R04, R10, R11).
- **Excluded** when `first_order` is true (Profile-23).

### Item b (Cookies)
- **Included** when `birthday` is true (R04, R10, R11).
- **Excluded** when `first_order` and `gift_wrap` are both true (R12).

### Item c (Birthday card)
- **Included** when `birthday` is true and `first_order` is false (R10, R11).
- **Excluded** when `first_order` is true (Profile-23).

### Item d (Tasting sample)
- **Included** when `first_order` is true (R13, Profile-23).
- **Also included** when `gift_wrap` is true (R14).

### Item e (Decorative ribbon)
- **Included** when `gift_wrap` is true (R14).

### Item f (Extra cushioning pad)
- **Included** when `courier` is true (R10, Profile-23).

### Item x (Brand sticker)
- **Included** when `member` is true (R15).

### Item y (Coaster)
- **Excluded** (no evidence found).

## Profile-Specific Examples

### Profile: birthday=true, first_order=true, gift_wrap=true (R14)
- **Required items**: a (Tea), b (Cookies), d (Tasting sample), e (Ribbon)
- **Excluded items**: c (Birthday card) (due to first_order=true)

### Profile: birthday=true, first_order=true, courier=true (Profile-23)
- **Required items**: a (Tea), b (Cookies), d (Tasting sample), f (Cushioning pad)

### Profile: member=true, gift_wrap=false, courier=false (R19)
- **Required items**: a (Tea), b (Cookies), d (Tasting sample)

### General Patterns
- **Gift wrapping (gift_wrap=true)** triggers a/b/e when first_order=true.
- **First orders (first_order=true)** exclude c even when birthday=true.
- **Courier delivery (courier=true)** triggers f.
- **Brand stickers (x)** are member-dependent.
- **Coasters (y)** have no consistent inclusion pattern.

