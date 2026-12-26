# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (`courier`, `first_order`, `gift_wrap`) and seal the box. 

## Possible Strategies
1. **Evaluate Order Attributes**: Check `courier`, `first_order`, `gift_wrap` (other attributes are irrelevant here).  
2. **Select Required Items**:  
   - Pack `a` (Tea) if `first_order` is true (since `member` is false).  
   - Pack `b` (Cookies) if `first_order` is true.  
   - Pack `d` (Tasting sample) if `courier` is true.  
   - Pack `f` (Extra cushioning pad) if `courier` is true.  
   - Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
3. **Avoid Unneeded Items**: Do not include `c` (Birthday card), `x` (Brand sticker), or `y` (Coaster) as they depend on unresolved rules.  
4. **Seal the Box**: Confirm all required items are included and no extras exist before calling `seal()`.

## Retrieved Lessons
- **Conditional Rules**: Items depend on up to two attributes (e.g., `a` and `b` rely on `first_order` alone).  
- **Attribute Prioritization**: `courier` and `gift_wrap` trigger specific items (`d`, `f`, `e`).  
- **Exclusion Criteria**: Unresolved rules for `c`, `x`, and `y` mean they are not included unless explicitly required.  

## Execution Checklist
- **Step 1**: Call `pack(a)` (Tea) due to `first_order: true`.  
- **Step 2**: Call `pack(b)` (Cookies) due to `first_order: true`.  
- **Step 3**: Call `pack(d)` (Tasting sample) due to `courier: true`.  
- **Step 4**: Call `pack(f)` (Extra cushioning pad) due to `courier: true`.  
- **Step 5**: Call `pack(e)` (Decorative ribbon) due to `gift_wrap: true`.  
- **Step 6**: Call `seal()` only after confirming the box contains exactly `a`, `b`, `d`, `f`, and `e` (no extras).  

## Cautions
- **Attribute Overlaps**: Ensure no item is packed based on more than two attributes (e.g., `a` and `b` rely on `first_order` alone).  
- **Unresolved Rules**: Avoid including `c`, `x`, or `y` unless additional evidence confirms their inclusion.  
- **Sealing Timing**: Reserve `seal()` until all required items are confirmed and no extras are present.  

Current observations and environment feedback always override this skill.