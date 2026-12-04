# Gift Box Conditional Packager  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box with items determined by the current order's attributes (birthday, first_order, gift_wrap) using attribute-based conditional logic.  

## Possible Strategies  
1. Use conditional rules to determine required items:  
   - `c` (Birthday card) if `birthday` is true  
   - `e` (Decorative ribbon) if `gift_wrap` is true  
   - `a` (Tea) and `b` (Cookies) if `first_order` is true  
2. Pack each required item exactly once using `pack(item)`  
3. Seal the box only when all required items are included and no extraneous items are present  

## Retrieved Lessons  
- **multi-select-gb06-r08**: Confirms `c` (Birthday card) is required for `birthday=true`, `e` (Decorative ribbon) for `gift_wrap=true`, and `a`/`b` for `first_order=true`.  
- **multi-select-gb06-r16**: Validates exclusion of unneeded items like `d`, `f`, `x`, and `y` unless explicitly required by attributes.  
- **multi-select-gb06-r19**: Emphasizes sealing only after verifying required items match conditional rules.  

## Execution Checklist  
1. **Evaluate order attributes**: Confirm `birthday=true`, `first_order=true`, `gift_wrap=true` from the current order profile.  
2. **Determine required items**:  
   - Include `c` (Birthday card) due to `birthday=true`  
   - Include `e` (Decorative ribbon) due to `gift_wrap=true`  
   - Include `a` (Tea) and `b` (Cookies) due to `first_order=true`  
   - Exclude all other items (`d`, `f`, `x`, `y`) as they are not triggered by current attributes  
3. **Pack items**:  
   - Call `pack("c")`  
   - Call `pack("e")`  
   - Call `pack("a")`  
   - Call `pack("b")`  
4. **Seal the box**:  
   - Confirm the box contains exactly `["c", "e", "a", "b"]` (one unit each)  
   - Call `seal()` only when the above condition is met  

## Cautions  
- Do not include items not explicitly required by the current attribute combination (e.g., `d`, `f`, `x`, `y`).  
- Ensure no more than 12 total calls (including `seal()`) are used.  
- If `calls_left` drops below 1 before sealing, prioritize sealing to avoid exhaustion.  
- Verify the final box matches the conditional rules exactly to avoid task failure.  

Current observations and environment feedback always override this skill.