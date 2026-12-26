# Gift-Box Conditional Pack  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box for orders with `gift_wrap: true`, applying store policy rules to include/exclude items based on order attributes.  

## Possible Strategies  
1. Use conditional logic from `conditional-item-inclusion` to determine required items.  
2. Pack exactly one unit of each required item (e.g., `e` for gift wrap).  
3. Seal the box only when all required items are present and no extraneous items are included.  

## Retrieved Lessons  
- **multi-select-gb03-r07**: When `gift_wrap: true`, include `e` (Decorative ribbon). Exclude `c` when `birthday: false`.  
- **multi-select-gb03-r20**: Default items like `a`/`b`/`d` are only included under specific conditions (not met here).  
- **multi-select-gb03-r15**: Explicitly exclude `x` (Brand sticker) and avoid unconditioned inclusions.  

## Execution Checklist  
1. **Check order attributes**: Confirm `gift_wrap: true`, `birthday: false`, `courier: false`, `member: false`, `first_order: false`.  
2. **Determine required items**:  
   - Include `e` (Decorative ribbon) due to `gift_wrap: true`.  
   - Exclude all other items (no attributes trigger their inclusion).  
3. **Pack items**:  
   - Call `pack("e")` once.  
4. **Seal the box**: Ensure only `e` is present, then call `seal()`.  

## Cautions  
- Do not assume items like `c` (Birthday card) are needed unless `birthday: true`.  
- Avoid adding items not explicitly required by the policy (e.g., `a`, `b`, `d`, `x`).  
- If `calls_left` drops below 1, prioritize sealing over additional packs.  

Current observations and environment feedback always override this skill.