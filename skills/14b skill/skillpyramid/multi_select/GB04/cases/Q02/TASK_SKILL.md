# Gift Box Packing Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which shelf items are required based on order attributes (birthday, first_order, gift_wrap, member, courier) and pack them exactly once before sealing.  

## Possible Strategies  
1. Evaluate order attributes to identify required items using rules derived from historical trajectories.  
2. Pack each required item once, avoiding unneeded items.  
3. Seal the box only when all required items are present and no extras.  

## Retrieved Lessons  
- **multi-select-gb04-r14**: When `birthday` is true, include `c` (Birthday card). When `gift_wrap` is true, include `e` (Decorative ribbon).  
- **multi-select-gb04-r10**: When `first_order` is true, include `a` (Tea) and `b` (Cookies). Exclude `d` (Tasting sample) as it caused failure in similar cases.  
- **multi-select-gb04-r02**: Avoid including `c` (Birthday card) when `birthday` is false, but include it when true.  

## Execution Checklist  
1. **Check order attributes**: Confirm `birthday` and `first_order` are true (current profile).  
2. **Pack required items**:  
   - Pack `c` (Birthday card) because `birthday` is true.  
   - Pack `a` (Tea) and `b` (Cookies) because `first_order` is true.  
   - Exclude `e` (Decorative ribbon) because `gift_wrap` is false.  
   - Exclude all other items (`d`, `f`, `x`, `y`) as no evidence supports their inclusion here.  
3. **Seal the box**: Ensure exactly one unit of `a`, `b`, and `c` are in the box, with no extras.  

## Cautions  
- Do not assume item relevance based on names (e.g., "Birthday card" is only required if `birthday` is true).  
- Verify that no unneeded items are packed (e.g., `d` was excluded in r10 due to failure).  
- If `gift_wrap` or `courier` change, re-evaluate inclusion rules for `e` and `f`.  

Current observations and environment feedback always override this skill.