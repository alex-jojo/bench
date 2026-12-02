---
name: multi-select-gb05-r13
description: |
  Gift Box Packing Rules Based on Order Attributes (reused logic)
---

### Purpose
Apply conditional item inclusion logic from the attribute-to-item-mapping skill to determine required items for gift box packing.

### When to Use
When determining which items to pack based on `gift_wrap`, `first_order`, `birthday`, `courier`, or other attributes.

### Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `courier`
- Shelf item IDs: `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`

### Workflow
1. [reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `courier` are evaluated | provides: conditional item inclusion logic]
2. **Seal** the box only when it contains exactly the required items (no extra or missing units).

### Verification
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure no unneeded items are included.

### Constraints / Guardrails
- Items are required based on at most two attributes.
- `y` is never required for `gift_wrap` = false.
- `f` is always required for `courier` = true.

### Output
A list of items packed based on the evaluated attributes, with no extras or omissions.
