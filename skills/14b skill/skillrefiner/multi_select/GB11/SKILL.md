---
name: gb11-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Policy Rules:**
1. **Item-specific conditions:**
   - Pack 'Extra cushioning pad' (f) **if courier is true**.
   - Pack 'Tea' (a), 'Cookies' (b), and 'Tasting sample' (d) **if first_order is true**.
   - Pack 'Decorative ribbon' (e) **if gift_wrap is true**.
   - Pack 'Birthday card' (c) **if both birthday and gift_wrap are true**.
   - Pack 'Tea' (a) and 'Cookies' (b) **if birthday is true** (in addition to first_order rules).

2. **Guardrails:**
   - **Before packing any item**, explicitly verify its required conditions against the current order's attributes (birthday, member, first_order, gift_wrap, courier).
   - **Exclude items** like 'Brand sticker' (x) or 'Coaster' (y) **unless explicitly required by policy rules**.
   - **Do not pack decorative ribbon** (e) **when gift_wrap is false**.
   - **Do not pack birthday card** (c) **when birthday is false**.
   - **Exclude tasting sample** (d) **when first_order is false**.

**Execution:**
- Use `pack(item)` for each required item (one unit per requirement).
- Use `seal()` when all required items are packed and no unneeded items are present.