---
name: gift-box-packing-policy-for-courier
description: |
  Apply conditional item inclusion rules for courier delivery using attribute-driven item inclusion
---

## Gift Box Packing Policy for Courier Delivery

### Purpose
Apply conditional item inclusion rules for courier delivery based on order attributes.

### When to Use
When `courier` is true and `gift_wrap` status determines additional requirements.

### Inputs / Expected Context
- Order attributes: `gift_wrap`, `courier`
- Shelf item IDs: `d`, `f`, `x`, `y`

### Workflow
1. [reuse skill: attribute-to-item-mapping | when: `courier` is true | provides: attribute-driven item inclusion]
2. **Seal** after confirming all required items are packed and no unneeded items are present.

### Verification
- Confirm `d`, `f`, and `x` are always included for `courier` = true.
- Ensure `y` is excluded when `gift_wrap` = false.

### Constraints / Guardrails
- `y` is never required for `gift_wrap` = false (confirmed in R01).
- `f` is always required for `courier` = true (confirmed in R03).

### Output
A sealed box containing exactly `d`, `f`, and `x` for courier delivery, with `y` excluded when `gift_wrap` = false.
