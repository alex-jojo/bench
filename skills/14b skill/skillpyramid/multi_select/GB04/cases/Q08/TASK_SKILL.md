# Gift Box Packing for Courier Deliveries to Members  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box for a courier delivery to a store member, following the store's fixed packing policy that evaluates attributes like `member`, `courier`, and `first_order`.  

## Possible Strategies  
1. Evaluate each shelf item against the packing policy rules derived from historical records and retrieved skills.  
2. Pack required items (exactly one unit each) based on the current order attributes:  
   - `member: true` → Include `b` (Cookies).  
   - `courier: true` → Include `f` (Extra cushioning pad).  
   - `first_order: false` → Include `a` (Tea).  
3. Exclude items not explicitly required by the policy (e.g., `c`, `d`, `e`, `x`, `y`).  
4. Seal the box when all required items are included and no extraneous items are present.  

## Retrieved Lessons  
- **multi-select-gb04-r08**: Birthday card (`c`) is only required if `birthday: true`, which is false in this profile.  
- **multi-select-gb04-r11**: Courier delivery (`courier: true`) and member status (`member: true`) require specific items like `f` (Extra cushioning pad) and `b` (Cookies).  
- **multi-select-gb04-r15**: Member status (`member: true`) requires `b` (Cookies), and `first_order: false` requires `a` (Tea).  

## Execution Checklist  
1. Confirm order attributes:  
   - `member: true` → Pack `b` (Cookies).  
   - `courier: true` → Pack `f` (Extra cushioning pad).  
   - `first_order: false` → Pack `a` (Tea).  
2. Do not pack `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster) as they are not required under these attributes.  
3. Use `pack(item)` for each required item (`a`, `b`, `f`) exactly once.  
4. Call `seal()` only when the box contains exactly one unit of each required item and no others.  

## Cautions  
- Ensure no unneeded items (e.g., `c`, `e`, `d`) are packed, as they will reduce the reward.  
- Verify that `a` (Tea) is packed due to `first_order: false`, even if not explicitly stated in all skills.  
- Confirm `f` (Extra cushioning pad) is included for `courier: true`, as it is critical for delivery safety.  
- The 12-call limit allows flexibility, but avoid unnecessary `pack()` calls for unneeded items.  

Current observations and environment feedback always override this skill.