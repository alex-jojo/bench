# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules


For detailed evidence supporting these rules, see [applicability-evidence.md](references/applicability-evidence.md).

## Item inclusion rules

Use the recorded evidence for this store:
- **Tea (a)**: Required when `first_order` is true.
- **Birthday card (c)**: Required when `birthday` is true.
- **Tasting sample (d)** and **Coaster (y)**: Never required.
- **Decorative ribbon (e)**: Required when `gift_wrap` is true.
- **Extra cushioning pad (f)**: Required when `courier` is true.
- **Brand sticker (x)**: Required only if `first_order` is true and `member` is false (see [applicability-evidence.md](references/applicability-evidence.md)).
- **Cookies (b)**: No confirmed rule (see [applicability-evidence.md](references/applicability-evidence.md)).

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.


### Validation Steps
1. Verify order attributes against item inclusion rules:
   - Include `a` if `first_order` is true.
   - Include `c` if `birthday` is true.
   - Include `e` if `gift_wrap` is true.
   - Include `f` if `courier` is true.
2. Exclude `d` and `y` always.
3. Include `x` only if `first_order` is true and `member` is false (see [applicability-evidence.md](references/applicability-evidence.md)).
4. Seal only after confirming all required items are packed once.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Evidence-based rules for item inclusion
---
# Applicability Evidence for Item Inclusion

## Confirmed Rules

### Tea (a)
- **Condition**: `first_order` is true
- **Evidence**: R12 (first_order: true, reward=1 for item a)

### Birthday card (c)
- **Condition**: `birthday` is true
- **Evidence**: R01, R10 (birthday: true, reward=1 for item c)

### Tasting sample (d)
- **Condition**: Never required
- **Evidence**: R12 (reward=0 for item d)

### Decorative ribbon (e)
- **Condition**: `gift_wrap` is true
- **Evidence**: R05 (reward=1 for item e when gift_wrap: true)

### Extra cushioning pad (f)
- **Condition**: `courier` is true
- **Evidence**: R12 (courier: true, reward=1 for item f)

### Coaster (y)
- **Condition**: Never required
- **Evidence**: R12 (reward=0 for item y)

### Brand sticker (x)
- **Condition**: `first_order` is true and `member` is false
- **Evidence**: R01 (member: false, first_order: true, reward=0 for item x)

## Pending Analysis
- **Cookies (b)**: No confirmed rule. Requires further records.

