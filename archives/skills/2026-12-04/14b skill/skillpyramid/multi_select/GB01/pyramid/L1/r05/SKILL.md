---
name: multi-select-gb01-r05
description: |
  Gift-Packing Skill (Provisional) with core rules delegated
---

# Gift-Packing Skill (Provisional)

## Purpose
Apply profile-specific packing rules while delegating core attribute-based inclusions to shared rules.

## When to Use
Used for gift-box packing when order attributes include birthday, gift_wrap, or courier flags, and requires profile-specific exclusions.

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, `courier`, `first_order`, and `member` attributes
- Access to shelf items a, b, c, d, e, f, x, y
- Delegation to [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes present | provides: automatic inclusion of c/e/f]

## Workflow
1. **Delegate core inclusions**:  
   [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes present | provides: automatic inclusion of c/e/f]  
2. **Apply profile-specific exclusions**:  
   - Exclude `b (Cookies)` and `x (Brand sticker)` unless explicitly required by other attributes (not currently defined)  
   - Avoid adding `a (Tea)`, `d (Tasting sample)`, or `y (Coaster)` unless confirmed by additional rules  
3. **Seal** when all required items are packed and no extras.

## Verification
- Confirm core rules applied:  
  - Item `c` present if `birthday` is true  
  - Item `e` present if `gift_wrap` is true  
  - Item `f` present if `courier` is true  
- Validate exclusions:  
  - No unneeded items like `b` or `x` in the box  
  - No extra copies of any items  

## Constraints / Guardrails
- Only applies exclusions for `b` and `x` (no definitive rules for other items)  
- Must be used with explicit delegation to core-packing-rules  
- Task failure in R05 indicates potential over-inclusion risks for `e` and `b`  

## Output
Gift box containing:  
- Exactly one unit each of required items c, e, and f (when applicable)  
- No unneeded items like b or x  
- All other items excluded unless explicitly required by additional rules
