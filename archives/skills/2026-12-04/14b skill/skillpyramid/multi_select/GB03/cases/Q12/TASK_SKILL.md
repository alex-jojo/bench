# Gift Box Conditional Pack (Profile-19)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Conditional item selection and packing for orders with `first_order = true` and `courier = true`, ensuring exactly one unit of required items with no extras.  

## Possible Strategies  
1. Evaluate shelf items against order attributes (`first_order`, `courier`) using policy rules.  
2. Pack required items once (a, b, d, f) based on conditional logic from retrieved skills.  
3. Seal the box only when all required items are present and no extras are included.  

## Retrieved Lessons  
- **multi-select-gb03-r13**: Conditional inclusion of `c` (Birthday card) and `e` (Ribbon) depends on `birthday` or `gift_wrap` (both false here).  
- **multi-select-gb03-r17**: `a` (Tea) and `b` (Cookies) are always included for `first_order = true`. `f` (Extra cushioning pad) is added if `courier = true`.  
- **multi-select-gb03-r18**: `d` (Tasting sample) is included when `first_order = true` and `courier = true`.  

## Execution Checklist  
1. **Check order attributes**: Confirm `first_order = true` and `courier = true`.  
2. **Pack required items**:  
   - `a` (Tea) and `b` (Cookies) are required for `first_order = true`.  
   - `d` (Tasting sample) is required for `first_order = true` and `courier = true`.  
   - `f` (Extra cushioning pad) is required for `courier = true`.  
3. **Exclude unneeded items**: `c`, `e`, `x`, `y` are not required under current attributes.  
4. **Seal the box**: Only after exactly one unit of `a`, `b`, `d`, and `f` are packed, with no extras.  

## Cautions  
- Avoid adding items not explicitly required by the policy or retrieved skills (e.g., `c`, `e`).  
- Ensure no duplicate items are packed (e.g., multiple `a` or `b`).  
- Verify `first_order` and `courier` attributes before applying inclusion rules.  

Current observations and environment feedback always override this skill.