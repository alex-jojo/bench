# Gift Box Policy Implementation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift-box packing according to a fixed policy tied to order attributes (`member`, `gift_wrap`) and shelf items.  

## Possible Strategies  
1. Evaluate shelf items against packing rules linked to order attributes.  
2. Pack one unit of each required item (e.g., `a`, `b` for members; `e` for gift wrap).  
3. Seal the box only when all required items are included exactly once.  

## Retrieved Lessons  
- **multi-select-gb01-r03**: Member status triggers inclusion of `a` (Tea) and `b` (Cookies).  
- **multi-select-gb01-r08**: `gift_wrap` = true triggers inclusion of `e` (Decorative ribbon).  
- **multi-select-gb01-r15**: Courier status (false here) would trigger `f` (Extra cushioning pad), but it is not required here.  

## Execution Checklist  
1. Confirm `member` = true → pack `a` (Tea) and `b` (Cookies).  
2. Confirm `gift_wrap` = true → pack `e` (Decorative ribbon).  
3. Ensure no other items (e.g., `c`, `f`, `d`, `x`, `y`) are added unless explicitly required by attributes.  
4. Call `seal()` only when the box contains exactly one unit of `a`, `b`, and `e` with no extraneous items.  

## Cautions  
- Do not add items not explicitly required by the policy (e.g., `c`, `f`).  
- Avoid extra copies of any item (e.g., multiple `a` or `b`).  
- If `courier` = true, include `f` (Extra cushioning pad), but it is false here.  

Current observations and environment feedback always override this skill.