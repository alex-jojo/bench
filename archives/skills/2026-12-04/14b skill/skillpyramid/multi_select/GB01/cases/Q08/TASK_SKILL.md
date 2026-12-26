# Gift Box Policy for Birthday Orders  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack gift boxes for orders marked as "Birthday occasion" (birthday=true) while adhering to the store's fixed packing policy.  

## Possible Strategies  
1. Evaluate each shelf item against the packing policy rules, prioritizing items explicitly tied to the `birthday` attribute.  
2. Use core delegation logic for conditional inclusions (e.g., `c` for birthday, `e` for gift wrap, `f` for courier).  
3. Avoid adding items not explicitly required by the current order attributes.  

## Retrieved Lessons  
- **multi-select-gb01-r15**: Core gift box packing rules delegate inclusion of `c` (Birthday card) when `birthday` is true.  
- **multi-select-gb01-r03**: Birthday-specific logic ensures `c` is included if `birthday` is true, regardless of other attributes.  
- **multi-select-gb01-r08**: Profile-based checks confirm no extraneous items (e.g., `a`, `b`, `d`, `x`, `y`) are added unless explicitly required.  

## Execution Checklist  
1. **Check order attributes**: Confirm `birthday=true`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=false`.  
2. **Pack required items**:  
   - Use `pack("c")` to include the Birthday card (required for `birthday=true`).  
   - Skip items `a`, `b`, `d`, `e`, `f`, `x`, `y` as they are not conditionally required by current attributes.  
3. **Seal the box**: Call `seal()` only when the box contains exactly one unit of `c` and no other items.  

## Cautions  
- Do not assume items like `a` (Tea) or `b` (Cookies) are required unless explicitly tied to `member=true` or other attributes.  
- Verify that no extra copies of `c` are added (e.g., avoid multiple `pack("c")` calls).  
- If `courier=true` or `gift_wrap=true` were present, include `f` or `e` respectively via core rules.  

Current observations and environment feedback always override this skill.