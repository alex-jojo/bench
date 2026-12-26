---
name: multi-select-gb03-r15
description: |
  Skill: Gift Box Packing Policy (Based on R15) with conditional inclusion delegation
---

# Gift Box Packing Policy (Based on R15)

## Purpose
Pack required items for gift boxes under R15 profile, delegating conditional inclusion of `c` and `e` to a shared skill.

## When to Use
Triggered by order attributes in R15 profile (e.g., `birthday: true`, `gift_wrap: false`, `courier: false`).

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `courier` (boolean), `first_order` (boolean), `member` (boolean).
- Shelf availability of items `a`, `b`, `d`, `x`, `y`, `f`.

## Workflow
1. **Check order attributes**: Verify `birthday`, `gift_wrap`, `courier`, `first_order`, and `member`.
2. **Delegate conditional inclusion**:  
   [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` | provides: automatic inclusion of `c`/`e` based on order attributes]
3. **Pack required items**:  
   - Always include `a` (Tea), `b` (Cookies), and `d` (Tasting sample) if their inclusion earned points in R15.  
   - Exclude `x` (Brand sticker) if `gift_wrap: false` and `courier: false`.  
4. **Seal only when**: The box contains exactly one unit of every required item (e.g., `a`, `b`, `d`) and **no unneeded items** (e.g., `x` under specified conditions).

## Verification
- Confirm that `x` is excluded when `gift_wrap: false` and `courier: false`.  
- Ensure no extraneous items (e.g., `x`) are included.  
- Ensure the reuse skill correctly applies to handle `c` and `e` inclusion based on `birthday`/`gift_wrap`.

## Constraints / Guardrails
- Only applies to items `a`, `b`, `d`, `x` under R15 profile.  
- Assumes shelf availability of required items.  
- Does not handle other items or attributes (e.g., `first_order`, `member`) beyond R15-specific logic.  

## Output
Exactly one unit of required items (`a`, `b`, `d`) and exclusion of `x` under specified conditions, with conditional inclusion of `c`/`e` managed via reuse skill.
