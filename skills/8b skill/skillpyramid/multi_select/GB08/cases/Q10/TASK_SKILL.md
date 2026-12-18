# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Analyze order attributes (birthday, member, courier) to identify required items
2. Verify item requirements against shelf inventory
3. Execute precise packing of required items
4. Seal the box with exactly one unit of each required item

## Retrieved Lessons
- **Item a (Tea)**: Always required (confirmed in multiple profiles)
- **Item b (Cookies)**: Required when gift_wrap is false (current profile condition)
- **Item c (Birthday card)**: Required when birthday is true (current profile condition)
- **Item f (Extra cushioning pad)**: Required when birthday is true (current profile condition)
- **Item x (Brand sticker)**: Required when member is true (current profile condition)
- **Item y (Coaster)**: Required when courier is true (current profile condition)
- **Item d (Tasting sample)**: Never required (confirmed in multiple profiles)
- **Item e (Decorative ribbon)**: Only required when gift_wrap is true (not applicable here)
- **Item y (Coaster)**: Required for courier delivery (current profile condition)

## Execution Checklist
- **Check order attributes**: birthday=true, member=true, courier=true, gift_wrap=false, first_order=false
- **Pack required items**:
  - Pack `a` (Tea) - Always required
  - Pack `b` (Cookies) - Required when gift_wrap is false
  - Pack `c` (Birthday card) - Required when birthday is true
  - Pack `f` (Extra cushioning pad) - Required when birthday is true
  - Pack `x` (Brand sticker) - Required when member is true
  - Pack `y` (Coaster) - Required when courier is true
- **Verify box contents**: Ensure exactly one unit of each required item (a, b, c, f, x, y) and no other items
- **Seal the box**: Call seal() only when the box contains exactly the required items

## Cautions
- Avoid adding items not specified in the packing rules (e.g., d, e)
- Reserve final seal call for exact item count verification
- Confirm requirements against all applicable attributes (birthday, member, courier)
- Do not assume requirements based solely on item names
- Current observations and environment feedback always override this skill