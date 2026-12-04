# Gift Box Conditional Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Conditional item selection for gift boxes based on order attributes (birthday, member, first_order, gift_wrap, courier).  

## Possible Strategies  
Evaluate each shelf item against order attributes using a schema-driven approach, pack exactly one unit of required items, and seal when complete.  

## Retrieved Lessons  
- **attribute-driven-item-inclusion-schema**: Provides framework for conditional item evaluation.  
- **multi-select-gb07-r04**: Demonstrates gift wrap profile handling (e.g., item `e` for `gift_wrap = true`).  
- **multi-select-gb07-r11**: Shows pattern for exact unit packing (no over-packing).  

## Execution Checklist  
1. **Parse order attributes**: Confirm `gift_wrap = true` (current profile).  
2. **Evaluate item requirements**:  
   - **Item `e` (Decorative ribbon)**: Required when `gift_wrap = true` (per schema and R04).  
   - **Other items**: No attributes (e.g., `birthday`, `member`, `courier`, `first_order`) are true to trigger additional inclusions.  
3. **Pack required items**: Use `pack("e")` to add one unit of Decorative ribbon.  
4. **Seal the box**: Call `seal()` after confirming exactly one unit of required items is present.  

## Cautions  
- Strictly adhere to "exactly one unit" requirement; avoid over-packing.  
- Ensure no items are included unless explicitly required by active attributes.  
- The fixed store policy may have specific item-attribute mappings not explicitly stated in the context.  

Current observations and environment feedback always override this skill.