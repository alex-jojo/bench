# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift packaging based on order attributes, pack exactly one unit of each, and seal the box.

## Possible Strategies
1. Identify required items using order attributes (birthday, member, courier)
2. Verify shelf availability for each required item
3. Execute pack operations for all required items
4. Seal the box when all required items are confirmed

## Retrieved Lessons
- **Item a (Tea):** Required when `member` is true (confirmed by reward in R15)
- **Item b (Cookies):** Required when `member` is true (confirmed by reward in R15)
- **Item c (Birthday card):** Required when `birthday` is true (confirmed by R19)
- **Item x (Brand sticker):** Required when `member` is true (confirmed by R15)
- **Item e (Decorative ribbon):** Not required when `gift_wrap` is false (confirmed by R15)
- **Item f (Extra cushioning pad):** Not required when `courier` is false (confirmed by R15)
- **Item y (Coaster):** No evidence of inclusion rules (unresolved)

## Execution Checklist
1. **Check order attributes:** birthday=true, member=true, courier=true, gift_wrap=false
2. **Pack required items:**
   - `a` (Tea) - Required for member=true
   - `b` (Cookies) - Required for member=true
   - `c` (Birthday card) - Required for birthday=true
   - `x` (Brand sticker) - Required for member=true
3. **Verify no extra items:** Ensure only required items are packed
4. **Seal the box:** Call `seal()` after confirming all required items are packed

## Cautions
- Avoid adding extra items beyond those specified by attributes
- Reserve final seal call until all required items are confirmed
- Do not include items with unresolved inclusion rules (e.g., y)
- Verify shelf availability before packing
Current observations and environment feedback always override this skill.