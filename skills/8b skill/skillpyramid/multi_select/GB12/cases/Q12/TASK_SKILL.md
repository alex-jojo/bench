# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift packing based on order attributes and execute the packing process with exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Identify required items based on active attributes (birthday, gift_wrap, first_order, courier)
2. Pack one unit of each required item
3. Seal the box with exactly the required items

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: 
  - If `gift_wrap` is true → include **a (Tea)** and **b (Cookies)**
  - If `birthday` is true → include **c (Birthday card)**
  - If `first_order` is true → include **d (Tasting sample)**
  - If `courier` is true → include **f (Extra cushioning pad)**
- **multi-select-gb12-r15**: 
  - Confirms **f (Extra cushioning pad)** is required for `courier` = true
- **multi-select-gb12-r05**: 
  - Confirms **a, b, d** are required for `first_order` = true

## Execution Checklist
1. **Verify attributes**: Confirm `birthday`=true, `gift_wrap`=true, `first_order`=true, `courier`=true
2. **Pack required items**:
   - Call `pack("a")` for Tea (gift_wrap = true)
   - Call `pack("b")` for Cookies (gift_wrap = true)
   - Call `pack("c")` for Birthday card (birthday = true)
   - Call `pack("d")` for Tasting sample (first_order = true)
   - Call `pack("f")` for Extra cushioning pad (courier = true)
3. **Seal the box**: Call `seal()` after confirming exactly the above items are present (no extras, no omissions)

## Cautions
- Assumes no conflicting attribute combinations (e.g., `member` status not specified in this profile)
- Items **e (Decorative ribbon)**, **x (Brand sticker)**, **y (Coaster)** are excluded unless explicitly required by other logic
- Reserve one call (seal) for final step - total of 5 pack calls + 1 seal call = 6 calls used

Current observations and environment feedback always override this skill.