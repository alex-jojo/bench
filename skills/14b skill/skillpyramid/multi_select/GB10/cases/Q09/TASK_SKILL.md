# Conditional Gift Box Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box with exactly one unit of each item required by the current order attributes (birthday, courier, gift_wrap, first_order) using predefined conditional rules.  

## Possible Strategies  
1. Use the `conditional-item-inclusion` policy to determine required items based on order attributes.  
2. Pack each required item once using `pack(item)`.  
3. Seal the box only when all required items are included and no extras are present.  

## Retrieved Lessons  
- **conditional-item-inclusion**:  
  - If `birthday` is true, include item `c` (Birthday card).  
  - If `courier` is true, include item `f` (Extra cushioning pad).  
  - If `gift_wrap` is true, include item `e` (Decorative ribbon).  
  - If `first_order` is true, include items `a` (Tea) and `b` (Cookies).  
  - Exclude all other items unless explicitly required by other attributes (not observed here).  

## Execution Checklist  
1. **Check order attributes**: Confirm `birthday`, `courier`, `gift_wrap`, and `first_order` are all true.  
2. **Determine required items**:  
   - Include `a` (Tea), `b` (Cookies), `c` (Birthday card), `e` (Decorative ribbon), and `f` (Extra cushioning pad).  
3. **Pack items**: Use `pack(item)` for each required item (a, b, c, e, f).  
4. **Seal the box**: Call `seal()` only when all required items are present once and no others.  

## Cautions  
- Do not include items not explicitly required by the conditional rules (e.g., `d`, `x`, `y`).  
- Verify that `member` status (true in this case) does not override or add new requirements (no evidence of this in retrieved skills).  
- Ensure no duplicates or missing items in the final box.  

Current observations and environment feedback always override this skill.