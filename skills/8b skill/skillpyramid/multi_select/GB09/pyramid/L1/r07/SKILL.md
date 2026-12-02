---
name: multi-select-gb09-r07
description: |
  Gift Box Packing Skill with Courier Cushioning
---

# Gift Box Packing Skill

## Applicability Rules
- **c (Birthday card)**: Required **only when** `birthday` is true.  
  *Evidence*: In R07, `birthday` was false, yet the box included `c` (incorrect), leading to task failure.  
- **e (Decorative ribbon)**: Required **when** `gift_wrap` is true.  
  *Evidence*: R07 had `gift_wrap` true but omitted `e`, suggesting it is required for gift wrapping.  
- **x (Brand sticker)**: Required **when** `gift_wrap` is true.  
  *Evidence*: R07 omitted `x` despite `gift_wrap` being true, implying it is a gift-wrap necessity.  
- **a (Tea), b (Cookies), d (Tasting sample), y (Coaster)**: Conditions **unresolved**.  
  *Uncertainty*: No conflicting examples or explicit rules in this trajectory. May depend on other attributes (e.g., `member`, `first_order`) or default inclusion.

## Packing & Sealing Procedure
1. **Check order attributes**: Confirm `birthday`, `gift_wrap`, and other flags.  
2. **Pack required items**:  
   - Always include `a`, `b`, `d`, `y` (no explicit rules, but they were included in R07).  
   - Include `e` and `x` **only if** `gift_wrap` is true.  
   - Include `c` **only if** `birthday` is true.  
   [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]  
3. **Seal**: Call `seal()` only when the box contains exactly the required items (no extras, no omissions).  

## Unresolved Cases
- **a, b, d, y**: No evidence to confirm or deny conditions. May depend on unobserved attributes (e.g., `member`, `first_order`).  
- **Potential conflicts**: If `gift_wrap` is true but `e` or `x` are missing, the box may still be valid if other rules override.
