# Gift Box Conditional Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Conditional item inclusion based on order attributes (member, birthday, first_order, gift_wrap, courier) when no active flags are present.  

## Possible Strategies  
1. Evaluate order attributes to determine required items using the fixed packing policy.  
2. Confirm no items are required when all attributes are false.  
3. Seal the box with zero items as no requirements are triggered.  

## Retrieved Lessons  
- **attribute-driven-item-inclusion-schema**: Items are only included if explicitly required by active attributes. With no attributes true, no items are required.  
- **multi-select-gb07-r04**: When `member` is false, items `a`, `b`, and `d` are not included.  
- **multi-select-gb07-r08**: When `first_order` is false, items `a` and `b` are not rewarded or required.  

## Execution Checklist  
1. Confirm all order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`) are false.  
2. Evaluate each shelf item against the packing policy:  
   - No item is required when no attributes are active.  
3. Ensure the box remains empty (no items packed).  
4. Call `seal()` to finalize the box with zero items.  

## Cautions  
- Do not assume default inclusions; the policy requires explicit attribute triggers.  
- Sealing an empty box is valid when no items are required.  
- Verify environment feedback if task_success is unexpected.  

Current observations and environment feedback always override this skill.