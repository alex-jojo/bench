# Gift Box Packing for Birthday & First-Order Profile  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift-box packing for orders with `birthday: true` and `first_order: true` attributes, ensuring compliance with the store's fixed policy.  

## Possible Strategies  
1. **Identify required items** based on `birthday` and `first_order` attributes.  
2. **Pack each required item exactly once**, avoiding unneeded items.  
3. **Seal the box** only after all required items are included and no extras are present.  

## Retrieved Lessons  
- **multi-select-gb02-r10**: Confirmed that `a (Tea)` and `b (Cookies)` are required when `first_order: true`.  
- **multi-select-gb02-r08**: Confirmed that `c (Birthday card)` is required when `birthday: true`.  
- **multi-select-gb02-r06**: Emphasized that unneeded items (e.g., `x`, `y`) must be excluded to avoid task failure.  

## Execution Checklist  
1. **Check order attributes**: Confirm `birthday: true` and `first_order: true`.  
2. **Pack required items**:  
   - Pack **a (Tea)** (required for `first_order: true`).  
   - Pack **b (Cookies)** (required for `first_order: true`).  
   - Pack **c (Birthday card)** (required for `birthday: true`).  
3. **Avoid unneeded items**: Do not pack `x (Brand sticker)`, `y (Coaster)`, `d`, `e`, or `f` (not required under current attributes).  
4. **Seal the box** only when the box contains exactly one unit each of **a**, **b**, and **c**, and no other items.  

## Cautions  
- Do not assume item requirements based on names (e.g., `c` is not automatically required for all orders).  
- Ensure no duplicates are packed (each required item must be included exactly once).  
- Verify sealing only after all required items are included and no extras are present.  
- If `courier: true` in future profiles, include `f (Extra cushioning pad)` as per policy.  

Current observations and environment feedback always override this skill.