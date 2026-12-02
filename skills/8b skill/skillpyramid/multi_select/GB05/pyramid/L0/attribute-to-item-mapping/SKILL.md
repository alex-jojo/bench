---
name: attribute-to-item-mapping
description: |
  Core logic for conditionally including items based on order attributes
---

### Purpose
Define the core logic of associating specific items with specific order attributes for conditional inclusion.

### When to Use
When determining which items to pack based on `gift_wrap`, `first_order`, `birthday`, `member`, `courier`, or other attributes.

### Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `member`, `courier`
- Shelf item IDs: `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`

### Workflow
1. **Check `gift_wrap`**: Pack `a`, `d`, `e` if true.
2. **Check `first_order`**: Pack `b` if true.
3. **Check `birthday`**: Pack `c` if true.
4. **Check `courier`**: Pack `d`, `f`, `x` if true.
5. **Check `member`**: Pack `a` if true.
6. **Avoid** `y` unless explicitly required by other attributes (unresolved).

### Verification
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure no unneeded items are included.

### Constraints / Guardrails
- Items are required based on at most two attributes.
- `y` is never required for `gift_wrap` = false (confirmed in R01).
- `f` is always required for `courier` = true (confirmed in R03).

### Output
A list of items packed based on the evaluated attributes, with no extras or omissions.

[reuse skill: attribute-to-item-mapping | when: attribute-driven item inclusion | provides: conditional item selection logic]
