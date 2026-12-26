# Gift Box Packing for Gift Wrap Profile  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift-box packing for orders with gift wrap, ensuring exactly one unit of required items and no extraneous additions.  

## Possible Strategies  
Determine required items by evaluating order attributes against packing policy, prioritizing items confirmed as always required (e.g., Tea and Cookies) and avoiding unneeded items (e.g., Coaster, Brand sticker). Seal only when all required items are included.  

## Retrieved Lessons  
- **multi-select-gb02-r10**: Confirmed that `y (Coaster)` is never required and `a (Tea)`, `b (Cookies)` are required when `first_order` is true.  
- **multi-select-gb02-r06**: Established that `a`, `b`, and `f` are always required in some profiles, but `x` is unneeded.  
- **multi-select-gb02-r15**: Emphasized that `a` and `b` are always required, while `c`, `d`, `x`, and `y` are unneeded when `birthday` is false.  

## Execution Checklist  
1. **Evaluate order attributes**:  
   - `birthday`: false (no Birthday card required).  
   - `first_order`: false (Tea and Cookies may not be required).  
   - `courier`: false (Extra cushioning pad not required).  
   - `gift_wrap`: true (no explicit rule, but may influence inclusion of ribbon).  
2. **Pack required items**:  
   - **a (Tea)**: Conflicting evidence (always required vs. only when `first_order` is true). Given `first_order` is false, avoid unless profile-specific rules override.  
   - **b (Cookies)**: Same as Tea.  
   - **e (Decorative ribbon)**: No explicit rule, but may be included for gift wrap.  
   - **c (Birthday card)**: Not required (`birthday` is false).  
   - **f (Extra cushioning pad)**: Not required (`courier` is false).  
   - **x (Brand sticker)**, **y (Coaster)**: Never required (per R10 and R15).  
3. **Seal the box** only when it contains exactly one unit of required items (e.g., `e` if included) and no others.  

## Cautions  
- Avoid assuming item requirements based on names (e.g., "Birthday card" not needed when `birthday` is false).  
- Verify item inclusion against packing policy, not just attribute matches.  
- Ensure no duplicate items are packed (e.g., avoid adding `e` twice).  

Current observations and environment feedback always override this skill.