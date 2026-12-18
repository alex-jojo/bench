---
name: multi-select-gb10-r05
description: |
  Skill: Gift Box Packing Rules for Profile-03 with gift_wrap reuse
---

# Skill: Gift Box Packing Rules for Profile-03  
## Purpose
Apply gift wrapping rules for Profile-03, including core gift wrapping items and conditional additions.

## When to Use
- When `gift_wrap` is true or false, and the box is being prepared for sealing.

## Inputs / Expected Context
- `gift_wrap`, `birthday`, `member`, `first_order`, and `courier` attributes.
- The box is empty or contains only required items.

## Workflow
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: core gift wrapping items]  
2. If `gift_wrap` is false:  
   - Pack `a` (Tea) if `member` is true.  
   - Pack `b` (Cookies) if `first_order` is false.  
   - Pack `d` (Tasting sample) if `birthday` is true.  
3. Seal the box only after confirming all required items are included and no extras are present.  

## Verification
- Confirm the box contains exactly `a`, `b`, and `f` when `gift_wrap` is true.  
- Ensure no other items are present unless explicitly required by other attributes (e.g., `birthday`, `courier`).  

## Constraints / Guardrails
- This skill delegates to `pack-a-b-f-for-gift-wrap` when `gift_wrap` is true.  
- Other items (e.g., `c`, `e`, `x`, `y`, `d`) are handled by separate rules and should not be included here.  
- This skill does **not** account for exceptions or additional conditions (e.g., `first_order`, `member`).  

## Output
- A sealed box containing required items based on `gift_wrap`, `birthday`, `member`, and `first_order` attributes.
