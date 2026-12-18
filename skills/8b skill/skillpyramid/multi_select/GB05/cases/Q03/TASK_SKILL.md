# Conditional Gift Box Packing for Birthday, Member, and First-Order Profiles  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which shelf items to pack based on the order attributes `birthday`, `member`, and `first_order`, ensuring exactly one unit of each required item is included before sealing.  

## Possible Strategies  
1. **Evaluate Attribute Dependencies**:  
   - **Birthday card (c)**: Required if `birthday` is true.  
   - **Cookies (b)**: Required if `first_order` is true.  
   - **Tasting sample (d)**: Required if `member` is true.  
   - **Tea (a)**: Required if `first_order` is true (since `courier` is false).  
   - **Brand sticker (x)**: Potentially required for `member` = true, but historical data suggests it may not be needed in this profile.  

2. **Avoid Unneeded Items**:  
   - Exclude `e` (Decorative ribbon) and `y` (Coaster) since `courier` and `gift_wrap` are false.  
   - Avoid `f` (Extra cushioning pad) and `x` (Brand sticker) unless explicitly required by attribute combinations.  

3. **Sealing Condition**:  
   - Only call `seal()` when the box contains **exactly** `a`, `b`, `c`, and `d` (one unit each) with no extras.  

## Retrieved Lessons  
- **conditional-item-packing-based-on-order-attributes**: Items are tied to at most two attributes; use attribute truth values to determine inclusion.  
- **multi-select-gb05-r02**: `c`, `b`, `d`, and `a` are explicitly linked to `birthday`, `first_order`, `member`, and `first_order`/`courier` respectively.  
- **multi-select-gb05-r14**: `x` (Brand sticker) is unneeded for `member` = true in this profile.  

## Execution Checklist  
- **Check Order Attributes**: Confirm `birthday` = true, `member` = true, `first_order` = true.  
- **Pack Items**:  
  - `a` (Tea) → `first_order` is true.  
  - `b` (Cookies) → `first_order` is true.  
  - `c` (Birthday card) → `birthday` is true.  
  - `d` (Tasting sample) → `member` is true.  
- **Avoid Extras**: Do not pack `e`, `f`, `x`, or `y` unless explicitly required.  
- **Seal Box**: Call `seal()` only when the box contains exactly `a`, `b`, `c`, and `d` (one unit each).  

## Cautions  
- **Attribute Conflicts**: `gift_wrap` and `courier` are false, so items tied to these attributes (e.g., `e`, `y`) are excluded.  
- **Historical Ambiguity**: `x` (Brand sticker) may or may not be required for `member` = true; avoid including it unless confirmed.  
- **Exact Quantities**: Ensure no duplicates or omissions—each required item must appear **once**.  

Current observations and environment feedback always override this skill.