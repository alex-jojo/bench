---
name: gb02-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Packing Policy:**
1. **Mandatory items:** Always include items a (Tea) and b (Cookies) regardless of order attributes.
2. **Conditional items:**
   - Include item c (Birthday card) **if and only if** birthday is true.
   - Include item e (Decorative ribbon) **if and only if** gift_wrap is true.
   - Include item f (Extra cushioning pad) **if and only if** courier is true.
   - Include item x (Brand sticker) **if and only if** member is true AND courier is false.
3. **Exclusions:** No other items (d, y) are ever required. Verify all inclusions against these rules before packing.