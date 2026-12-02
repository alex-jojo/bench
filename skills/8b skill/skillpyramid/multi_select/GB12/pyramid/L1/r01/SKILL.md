---
name: multi-select-gb12-r01
description: |
  Gift Box Packing Rules for Profile-18 with conditional item inclusion
---

# Gift Box Packing Rules for Profile-18 with Conditional Item Inclusion

## Purpose
Applies attribute-based item inclusion logic from a shared skill while adding profile-specific rules for member, first_order, and gift_wrap conditions.

## When to Use
- When packing a gift box for Profile-18 with `member`, `first_order`, `gift_wrap`, or `birthday` attributes defined.

## Inputs / Expected Context
- `member` (boolean): Customer membership status.
- `first_order` (boolean): First-time purchase indicator.
- `gift_wrap` (boolean): Gift wrapping request.
- `birthday` (boolean): Birthday occasion flag.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: order attributes are defined | provides: core item inclusion logic]  
2. Explicitly include **f (Extra cushioning pad)** for `member=true` and `first_order=false` (shared rules already mandate **a** and **b**).  
3. Exclude **y (Coaster)** when `gift_wrap=false` (shared rules handle this exclusion).  
4. Reserve **seal()** only after confirming all required items from shared rules and additional constraints.  

## Verification
- Confirm the box contains:  
  - Core items from shared rules (a, b, c, d, e based on attributes)  
  - **f** when `member=true` and `first_order=false`  
  - No extras or omissions  

## Constraints / Guardrails
- This skill delegates core logic to the shared skill and only adds specific rules for **f** inclusion.  
- Items not covered by shared rules (e.g., **x**) should not be included unless explicitly required.  
- Assumes shared skill correctly handles exclusion logic for **y** when `gift_wrap=false`.

## Output
- A gift box containing items required by shared rules plus **f** for `member=true` and `first_order=false`.
