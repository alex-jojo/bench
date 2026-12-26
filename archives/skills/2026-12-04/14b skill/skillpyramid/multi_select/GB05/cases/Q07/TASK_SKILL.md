# Conditional Gift Box Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack gift boxes for orders with attributes: `birthday: true`, `gift_wrap: true`, and `member: true`, ensuring exactly one unit of each required item is included.  

## Possible Strategies  
1. Use `conditional-gift-item-inclusion` to determine standard gift items (`c`, `e`, `f`).  
2. Include `x` (Brand sticker) if `member: true`.  
3. Include `y` (Coaster) if `gift_wrap: true`.  
4. Avoid items not explicitly required by rules (e.g., `a`, `b`, `d`).  

## Retrieved Lessons  
- **conditional-gift-item-inclusion**: Includes `c` (Birthday card) if `birthday: true`, `e` (Decorative ribbon) if `gift_wrap: true`, and `f` (Extra cushioning pad) if `courier: true`.  
- **multi-select-gb05-r01**: Includes `x` (Brand sticker) if `member: true` and `y` (Coaster) if `gift_wrap: true`.  

## Execution Checklist  
1. **Check order attributes**: Confirm `birthday: true`, `gift_wrap: true`, `member: true`, `courier: false`.  
2. **Pack standard items**:  
   - Call `pack("c")` for `birthday: true`.  
   - Call `pack("e")` for `gift_wrap: true`.  
   - Skip `f` (courier is false).  
3. **Pack profile-specific items**:  
   - Call `pack("x")` for `member: true`.  
   - Call `pack("y")` for `gift_wrap: true`.  
4. **Verify exclusivity**: Ensure no unneeded items (e.g., `a`, `b`, `d`) are added.  
5. **Seal the box**: Call `seal()` only when all required items are present once.  

## Cautions  
- Do not include items like `a`, `b`, or `d` unless explicitly required by rules.  
- Ensure `seal()` is called only after all required items are packed exactly once.  
- If `calls_left` drops below 4 before sealing, verify no missing items.  

Current observations and environment feedback always override this skill.