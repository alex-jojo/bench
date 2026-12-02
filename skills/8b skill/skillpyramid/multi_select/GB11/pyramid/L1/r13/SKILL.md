---
name: multi-select-gb11-r13
description: |
  Gift Packing Skill with conditional item inclusion based on order attributes
---

## Gift Packing Skill with Conditional Item Inclusion

### Applicability Rules
- **a (Tea)**: Required if `first_order` is true (explicit rule)
- **b (Cookies)**: Required if `first_order` is true (via shared skill)
- **d (Tasting sample)**: Required if `first_order` is true (via shared skill)
- **f (Extra cushioning pad)**: Required if `courier` is true (via shared skill)
- **e (Decorative ribbon)**: Not required here (`gift_wrap` is false)
- **x (Brand sticker)** and **y (Coaster)**: Not required in this case

### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: b, d]
2. If `first_order` is true, pack **a** (Tea)
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: f]
4. Seal the box only after confirming all required items are included and no extras are present

### Verification
- Confirm **a** is included when `first_order` is true
- Ensure **b**, **d**, and **f** are included via shared skill logic
- Verify no unneeded items (like **e**, **x**, or **y**) are packed

### Constraints / Guardrails
- Explicitly handles **a** as a first_order-specific item outside shared skill
- Relies on shared skill for **b**, **d**, and **f** logic
- Assumes no overlap between `first_order` and other attributes unless explicitly stated
