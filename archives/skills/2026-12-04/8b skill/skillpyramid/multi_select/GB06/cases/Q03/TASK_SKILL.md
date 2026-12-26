# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Identify required items using attribute-based rules from historical data
2. Pack exactly one unit of each required item
3. Seal the box after verification

## Retrieved Lessons
- **Item a (Tea):** Required when `member` is true (confirmed by reward in R15)
- **Item b (Cookies):** Required when `member` is true (confirmed by reward in R15)
- **Item c (Birthday card):** Required when `birthday` is true (confirmed by R19)
- **Item d (Tasting sample):** Required when `first_order` and `member` are true (confirmed by R14)
- **Item x (Brand sticker):** Required when `member` is true (confirmed by R15)
- **Item e (Decorative ribbon):** Not required when `gift_wrap` is false
- **Item f (Extra cushioning pad):** Not required when `courier` is false
- **Item y (Coaster):** Not required in this profile

## Execution Checklist
1. **Check order attributes:** birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. **Pack required items:**
   - Pack `a` (Tea) if `member` is true
   - Pack `b` (Cookies) if `member` is true
   - Pack `c` (Birthday card) if `birthday` is true
   - Pack `d` (Tasting sample) if `first_order` and `member` are true
   - Pack `x` (Brand sticker) if `member` is true
3. **Verify no unneeded items are included** (e.g., avoid `e`, `f`, `y`)
4. **Call seal()** when box contains exactly the required items (no extras)

## Cautions
- Ensure no unneeded items are included (e.g., `e`, `f`, `y`)
- Verify exactly one unit of each required item is packed
- Reserve one call to finish with seal()
- This skill assumes fixed packing policy; adapt to current observation