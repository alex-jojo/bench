# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (birthday, member, etc.), pack exactly one unit of each required item, and seal the box with no unneeded items.

## Possible Strategies
1. Evaluate order attributes to identify required items
2. Pack one unit of each required item
3. Seal the box when it contains exactly the required items

## Retrieved Lessons
- **Conditional Item Inclusion**: 
  - If `member` is true: Include **a (Tea)** and **b (Cookies)** 
  - If `birthday` is true: Include **c (Birthday card)** 
  - If `gift_wrap` is true: Include **e (Decorative ribbon)** 
  - If `first_order` is true: Include **d (Tasting sample)** 
- **Exclusions**: 
  - **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)** are not required for this profile 
  - Never include items not specified by active attributes

## Execution Checklist
1. **Check order attributes**: 
   - `birthday` = true 
   - `member` = true 
   - `first_order` = false 
   - `gift_wrap` = false 
   - `courier` = false 
2. **Pack required items**: 
   - Call `pack("a")` for Tea (member = true) 
   - Call `pack("b")` for Cookies (member = true) 
   - Call `pack("c")` for Birthday card (birthday = true) 
3. **Verify box contents**: 
   - Ensure box contains exactly **a**, **b**, and **c** 
   - No other items (e.g., **d**, **e**, **f**, **x**, **y**) should be present 
4. **Seal the box**: 
   - Call `seal()` after confirming correct contents 

## Cautions
- Do not include **d**, **e**, **f**, **x**, or **y** unless explicitly required by attributes 
- Reserve one call (seal) to finish 
- Ensure no extra units of required items are packed 
- Verify all required items are included based on active attributes 

Current observations and environment feedback always override this skill.