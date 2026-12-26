# Gift Box Conditional Packager  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box with items conditionally selected based on order attributes (`birthday`, `first_order`) and sealed when all required items are included.  

## Possible Strategies  
1. Evaluate order attributes (`birthday`, `first_order`) to determine item inclusion rules.  
2. Pack items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) if `first_order` is true.  
3. Use conditional logic to include `c` (Birthday card) if `birthday` is true.  
4. Exclude items not explicitly required by the order attributes (e.g., `e`, `f`, `x`, `y`).  
5. Seal the box only when exactly one unit of each required item is present.  

## Retrieved Lessons  
- **multi-select-gb03-r20**: Items `a`, `b`, and `d` are conditionally included when `first_order` is true.  
- **multi-select-gb03-r09**: `c` (Birthday card) is included when `birthday` is true, while `y` (Coaster) is excluded in this profile.  
- **multi-select-gb03-r12**: Profile-specific logic for `first_order`-driven item inclusion.  

## Execution Checklist  
1. Confirm `first_order` is true:  
   - Pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) once each.  
2. Confirm `birthday` is true:  
   - Pack `c` (Birthday card) once.  
3. Exclude all other items (`e`, `f`, `x`, `y`) as they are not required by current attributes.  
4. Ensure the box contains exactly one unit of `a`, `b`, `d`, and `c` with no extras.  
5. Call `seal()` only when the above conditions are met.  

## Cautions  
- Do not assume item inclusion based solely on item names (e.g., "Birthday card" does not automatically imply `birthday` is true).  
- Verify that `first_order` and `birthday` attributes are explicitly true in the current order.  
- Avoid adding items like `e` (Decorative ribbon) or `f` (Extra cushioning pad) unless `gift_wrap` or `courier` are true.  
- If `seal()` is called prematurely, the box may fail validation due to missing or extra items.  

Current observations and environment feedback always override this skill.