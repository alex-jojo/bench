# Gift-Box Conditional Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift-box packing for orders with conditional requirements based on attributes like `birthday` and `first_order`  

## Possible Strategies  
Use order attributes to determine required items via conditional logic:  
- Check if `birthday` is true (requires "Birthday card")  
- Check if `first_order` is true (requires "Tea" and "Cookies")  
- Avoid adding items not triggered by active attributes  

## Retrieved Lessons  
- **attribute-driven-item-inclusion-schema**: Evaluates order attributes to determine required items (e.g., `birthday` → "Birthday card", `first_order` → "Tea" and "Cookies").  
- **multi-select-gb07-r08**: Confirms "Tea" (a) and "Cookies" (b) are rewarded when `first_order` is true.  
- **multi-select-gb07-r17**: Notes "Birthday card" (c) is not included when `birthday` is true, but this may be an outlier (see below).  

## Execution Checklist  
1. Confirm order attributes:  
   - `birthday`: true → include "Birthday card" (c)  
   - `first_order`: true → include "Tea" (a) and "Cookies" (b)  
2. Pack each required item exactly once using `pack(item)`  
3. Seal the box with `seal()` only when all required items are present and no extras  

## Cautions  
- Do not include items like "Decorative ribbon" (e) or "Extra cushioning pad" (f) unless explicitly required by attributes.  
- Verify that `birthday` and `first_order` are the only active attributes (e.g., `member`, `gift_wrap`, `courier` are false in this case).  
- If task fails, check for missing items (e.g., "Birthday card" may be required despite some historical examples omitting it).  

Current observations and environment feedback always override this skill.