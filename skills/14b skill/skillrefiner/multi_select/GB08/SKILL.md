---
name: gb08-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Policy Rules:**
1. **Always include** items a (Tea) and b (Cookies) in every order.
2. **Conditionally include**:
   - Item c (Birthday card) **only if** `birthday=true`
   - Item e (Decorative ribbon) **only if** `gift_wrap=true`
   - Item f (Extra cushioning pad) **only if** `courier=true`
3. **Never include** items x (Brand sticker), y (Coaster), or d (Tasting sample) under any conditions.
4. Verify all attribute-dependent inclusions explicitly before packing.