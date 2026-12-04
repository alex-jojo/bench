---
name: gb03-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Packing Rules
1. **Core Items**: Always include Tea (a) and Cookies (b) unless explicitly excluded by attributes.
2. **Conditional Additions**:
   - Include Birthday card (c) if and only if `birthday` is true.
   - Include Decorative ribbon (e) if and only if `gift_wrap` is true.
   - Include Tasting sample (d) if `first_order` is true.
   - Include Extra cushioning pad (f) if `courier` is true.
3. **Guardrails**: Do not include any items not explicitly required by these rules (e.g., Brand sticker (x), Coaster (y)).
4. **Special Case**: When `gift_wrap` and `first_order` are both true, ensure items a, b, and d are included.
5. **Exclusion**: No other items (x, y) are ever required under any order attributes.
