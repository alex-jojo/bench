---
name: gift-box-packing-profile-06
description: |
  Skill for packing gift boxes according to Profile-06 rules with attribute-driven item inclusion
---

### Purpose
Apply conditional item inclusion logic from attribute-to-item-mapping with Profile-06-specific filters for never-required items.

### When to Use
When packing gift boxes for orders with Profile-06 rules, after evaluating order attributes via attribute-to-item-mapping.

### Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `member`, `courier`
- Shelf item IDs: `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`

### Workflow
1. [reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `member`, `courier` | provides: conditional item inclusion]
2. **Filter out** `x`, `e`, `c`, `f`, and `y` from the mapped items (confirmed in R14: these items were unneeded).
3. Seal only when the box contains exactly the required items (no extra units).

### Verification
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure no unneeded items are included (specifically exclude `x`, `e`, `c`, `f`, and `y`).

### Constraints / Guardrails
- Items are required based on at most two attributes.
- `y` is never required for `gift_wrap` = false (confirmed in R01).
- `f` is excluded per Profile-06 rules despite general requirements in attribute-to-item-mapping.

### Output
A list of items packed based on the evaluated attributes, with no extras or omissions.
