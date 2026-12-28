---
name: multi-select-gb06-r12
description: |
  When to use multi-select-gb06-r12.
---

### Skill: Gift Packing for Courier Delivery with Gift Wrap

**Applicability:**
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **a (Tea):** Required when `gift_wrap` is true.
- **e (Decorative ribbon):** May be required for `gift_wrap` but not confirmed in this example.
- **x (Brand sticker):** May be required for `courier` but not confirmed in this example.
- **c (Birthday card):** Never required (birthday is false in this case).
- **d (Tasting sample):** Never required.
- **y (Coaster):** Never required.

**Packing Procedure:**
1. [reuse skill: attribute-driven-packing | when: gift_wrap is true | provides: attribute-driven packing logic]
2. Seal only after confirming all required items (as per policy) are included.

**Unresolved Uncertainties:**
- **e (Decorative ribbon):** Not included in this example despite `gift_wrap` being true. Could be required for `gift_wrap` but not confirmed.
- **x (Brand sticker):** Not included in this example despite `courier` being true. Could be required for `courier` but not confirmed.

**Evidence:**
- In trajectory R12, `gift_wrap` is true, and `f`, `b`, and `a` are packed. The task fails, suggesting additional items (e.g., e, x) may be required for a successful seal. However, this example does not confirm these requirements definitively.
- The policy requires that the sealed box contain exactly the required items. This example shows that packing only `f`, `b`, and `a` is insufficient, indicating other items may be needed based on attributes not explicitly confirmed here.
