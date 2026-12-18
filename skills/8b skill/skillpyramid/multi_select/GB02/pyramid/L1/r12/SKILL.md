---
name: multi-select-gb02-r12
description: |
  Skill: Gift Box Packing for First Orders using Conditional Item Inclusion
---

# Gift Box Packing for First Orders

## Purpose
Packs gift boxes for first-time customers by delegating conditional item inclusion logic to a shared skill.

## When to Use
- When packing a gift box for a customer's first order (`first_order: true`).  
- When the policy requires conditional inclusion of items like tea, cookies, and cushioning pads.  

## Inputs / Expected Context
- `first_order: true` (required for this skill).  
- `gift_wrap` (boolean): Influences inclusion of decorative ribbon (`e`).  
- `birthday` (boolean): Influences inclusion of birthday card (`c`).  
- `member` (boolean): May influence inclusion of tea (`a`) and cookies (`b`).  
- `courier` (boolean): May influence inclusion of extra cushioning (`f`).  

## Workflow
1. **Trigger Conditional Logic:** [reuse skill: conditional-item-inclusion | when: first_order: true | provides: conditional item inclusion based on order attributes]  
2. **Seal Box:** Confirm the box contains exactly the required items (no extras).  

## Verification
- Confirm that the box contains items specified by `conditional-item-inclusion` for `first_order: true`.  
- Ensure no unneeded items are included (e.g., `x`, `y`, `f` unless explicitly required).  

## Constraints / Guardrails
- Relies on `conditional-item-inclusion` for item inclusion logic.  
- Only applies to `first_order: true` orders.  
- Does not handle untested dependencies like `courier: true` requiring `f`.  

## Output
- A sealed box containing exactly the items required by `first_order: true` and other active order attributes.
