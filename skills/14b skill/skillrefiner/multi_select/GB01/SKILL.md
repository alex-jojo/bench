---
name: gb01-policy
description: Complete gift-box packing tasks using the instance policy with explicit validation.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence and validate all item inclusions against the fixed policy.

## Procedure

1. **Explicit validation**: Before packing any item, verify it is required by the current order attributes according to the fixed packing policy (always/never required or matching at most two attributes).

2. **Conditional inclusions**:
   - Pack 'Birthday card' (c) **if** 'birthday' is true.
   - Pack 'Decorative ribbon' (e) **if** 'gift_wrap' is true.
   - Pack 'Extra cushioning pad' (f) **if** 'courier' is true.
   - Pack 'Tea' (a) and 'Cookies' (b) **only if** 'first_order' is true.

3. **Exclusions**:
   - Do not include 'Tea' (a) or 'Cookies' (b) when 'first_order' is false or when other attributes (e.g., 'gift_wrap') necessitate different items.

4. **Default items**: Include default items (Tea/a, Cookies/b) **only** when explicitly required by the policy and not excluded by other attributes.

## Guardrails

- Never assume items are required without explicit policy validation.
- Differentiate between conditionally required and always/never required items.
- Prioritize explicitly required items (e.g., e for gift_wrap) over default items when conflicts arise.