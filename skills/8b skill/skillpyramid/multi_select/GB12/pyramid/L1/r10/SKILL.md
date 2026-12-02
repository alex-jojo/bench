---
name: multi-select-gb12-r10
description: |
  Skill: Gift Box Packing Policy for Profile-17 with shared item inclusion rules
---

# Gift Box Packing Policy for Profile-17

## Purpose
Packs a gift box according to Profile-17 rules, reusing shared conditional logic for attribute-based item inclusion.

## When to Use
- When packing a gift box for Profile-17 with `gift_wrap`, `member`, `first_order`, or `birthday` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if delivery is via courier.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `birthday`, `first_order`, `gift_wrap` are true | provides: `c`, `d`, `e` inclusion]  
2. Pack `f` (Extra cushioning pad) if `courier` is true.  
3. Pack `b` (Cookies) if `member` is false.  
4. Pack `a` (Tea) if `gift_wrap` is false.  
5. Seal the box only after confirming all required items are included.  

## Verification
- Confirm the box contains:  
  - `c` (Birthday card) when `birthday` is true  
  - `d` (Tasting sample) when `first_order` is true  
  - `e` (Decorative ribbon) when `gift_wrap` is true  
  - `f` (Extra cushioning pad) when `courier` is true  
  - `b` (Cookies) when `member` is false  
  - `a` (Tea) when `gift_wrap` is false  
- Ensure no other items are included unless explicitly required.

## Constraints / Guardrails
- This skill delegates attribute-based inclusion to the shared skill.  
- Items not covered by these rules (e.g., `x`, `y`) should not be included unless explicitly required.  
- The shared skill handles `c`, `d`, `e` inclusion; this skill adds `f`, `b`, and `a` logic.  

## Output
- A sealed box containing items required by Profile-17 rules, with no unneeded or extra items.
