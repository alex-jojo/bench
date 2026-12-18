---
name: conditional-item-inclusion
description: |
  Adds items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on order attributes: birthday, gift_wrap, and courier.
---

## Conditional Item Inclusion

### Purpose
Automatically includes items c, e, and f when their corresponding order attributes are true.

### When to Use
- When `birthday` is true (requires item c)
- When `gift_wrap` is true (requires item e)
- When `courier` is true (requires item f)

### Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`

### Workflow
1. If `birthday` is true, pack item `c` (Birthday card)
2. If `gift_wrap` is true, pack item `e` (Decorative ribbon)
3. If `courier` is true, pack item `f` (Extra cushioning pad)
4. Do not include other items (a, b, d, x, y) as they are governed by separate rules.

### Verification
- Confirm items `c`, `e`, and `f` are included exactly when their corresponding attributes are true.
- Ensure no other items are added unless explicitly required by other skills.

### Constraints / Guardrails
- Only handles items c, e, and f based on the specified attributes.
- Does not manage inclusion of a, b, d, x, y (covered in other skills).
- Requires explicit attribute checks for each item.

### Output
- A box containing exactly items c, e, and f when their respective attributes are true, with no additional items.
