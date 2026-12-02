---
name: multi-select-gb05-r09
description: |
  Gift Box Packing Rules for Profile-15 with Attribute Mapping (reused logic)
---

### Purpose
Apply conditional item inclusion logic from the core attribute-to-item-mapping skill to profile-specific packing rules.

### When to Use
When executing gift box packing for profile-15 (birthday: true, member: true, first_order: true, gift_wrap: true, courier: false) with attribute-based item selection.

### Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `member`, `courier`
- Shelf item IDs: `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`

### Workflow
1. [reuse skill: attribute-to-item-mapping | when: attribute-based inclusion | provides: conditional item selection]
2. **Seal** the box only after confirming all required items are included and no unneeded items are present.  

### Verification
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure no unneeded items are included.

### Constraints / Guardrails
- Items are required based on at most two attributes.
- `y` is never required for `gift_wrap` = false (confirmed in R01).
- `f` is always required for `courier` = true (confirmed in R03).

### Output
A list of items packed based on the evaluated attributes, with no extras or omissions.
