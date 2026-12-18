---
name: multi-select-gb03-r08
description: |
  Gift Box Packing Rules Based on Gift Wrap Attribute with Conditional Item Inclusion
---

# Gift Box Packing Rules Based on Gift Wrap Attribute with Conditional Item Inclusion

## Purpose
Packs gift box items based on gift_wrap attribute, delegating conditional item inclusion to a shared skill.

## When to Use
- When gift_wrap attribute is true
- When courier attribute is true (for cushioning pad inclusion)

## Inputs / Expected Context
- gift_wrap (boolean)
- courier (boolean)
- birthday (boolean, for potential future expansion)
- member (boolean, for potential future expansion)
- first_order (boolean, for potential future expansion)

## Workflow
1. **Pack `a` (Tea)** and `b` (Cookies) if `gift_wrap` is true.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap=true | provides: decorative ribbon]
3. [reuse skill: conditional-include-e-f | when: courier=true | provides: extra cushioning pad]
4. Seal the box only after including exactly `a`, `b`, and the items added by the conditional inclusion rule (no more, no less).  
5. Avoid adding other items unless explicitly required by additional attributes (unresolved).  

## Verification
- Confirm `a` and `b` are present when `gift_wrap` is true
- Confirm `e` (Decorative ribbon) is present when `gift_wrap` is true
- Confirm `f` (Extra cushioning pad) is present when `courier` is true
- Ensure no other items are included

## Constraints / Guardrails
- Only handles `a`, `b`, `e`, and `f` inclusion
- Does not override other item rules
- Requires explicit attribute checks
- No additional items may be added without explicit rules

## Output
- Box contains `a`, `b`, and items from the conditional inclusion rule
- No other items included
- Sealed only when exact requirements are met
