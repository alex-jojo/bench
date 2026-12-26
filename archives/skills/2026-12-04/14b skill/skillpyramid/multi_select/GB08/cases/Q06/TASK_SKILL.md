# Gift Box Conditional Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift Box Packing with Conditional Items. Ensure the box contains exactly one unit of every required item based on order attributes (member, gift_wrap, courier, etc.), and seal it properly.  

## Possible Strategies  
1. **Evaluate order attributes** (member, gift_wrap, courier, birthday, first_order) to determine required items.  
2. **Pack each required item exactly once** using the `pack(item)` tool.  
3. **Seal the box** only when all required items are present and no extras are included.  

## Retrieved Lessons  
- **multi-select-gb08-r19**: When `member: true`, items `a` (Tea) and `b` (Cookies) are required. When `courier: false`, item `d` (Tasting sample) is required.  
- **multi-select-gb08-r11**: When `gift_wrap: true`, item `e` (Decorative ribbon) is required.  
- **multi-select-gb08-r18**: When `gift_wrap: true`, item `e` (Decorative ribbon) is required regardless of other attributes.  
- **multi-select-gb08-r16**: Item `c` (Birthday card) is required only when `birthday: true`, which is not the case here.  

## Execution Checklist  
1. **Check order attributes**:  
   - `member: true` → Include `a` (Tea) and `b` (Cookies).  
   - `courier: false` → Include `d` (Tasting sample).  
   - `gift_wrap: true` → Include `e` (Decorative ribbon).  
   - `birthday: false` → Exclude `c` (Birthday card).  
2. **Pack items**:  
   - Use `pack("a")`, `pack("b")`, `pack("d")`, and `pack("e")` to add one unit of each required item.  
   - Avoid packing `c`, `f`, `x`, or `y` as they are not required under these conditions.  
3. **Seal the box**:  
   - Confirm the box contains exactly `["a", "b", "d", "e"]` (no duplicates, no missing items).  
   - Use `seal()` to finalize.  

## Cautions  
- **Avoid overpacking**: Do not include items not explicitly required by the current order attributes.  
- **Verify conditions**: Double-check `member`, `courier`, and `gift_wrap` status before adding items.  
- **Sealing timing**: Only call `seal()` after all required items are packed and no extras are present.  

Current observations and environment feedback always override this skill.