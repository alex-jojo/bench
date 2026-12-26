# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like birthday, gift wrapping, and customer status.

## Possible Strategies
1. Evaluate order attributes: birthday, member, courier, gift_wrap, first_order
2. Apply conditional rules to select required items:
   - Pack `c` (Birthday card) if `birthday`=true
   - Pack `f` (Extra cushioning pad) if `courier`=true
   - Pack `a` (Tea) and `b` (Cookies) if `member`=true
   - Avoid extra items not specified by rules
3. Seal the box only after confirming exact item counts match required rules

## Retrieved Lessons
- **Birthday card (c)**: Required when `birthday`=true (confirmed in historical records)
- **Extra cushioning pad (f)**: Required when `courier`=true (confirmed in historical records)
- **Tea (a) and Cookies (b)**: Required when `member`=true (confirmed in historical records)
- **Gift wrapping (e)**: Not required when `gift_wrap`=false (confirmed in historical records)
- **First order (a/b/d)**: Not required when `first_order`=false (confirmed in historical records)

## Execution Checklist
1. **Check order attributes**: birthday=true, member=true, courier=true, gift_wrap=false, first_order=false
2. **Pack required items**:
   - `pack("c")` for birthday
   - `pack("f")` for courier
   - `pack("a")` and `pack("b")` for member
3. **Verify no extras**: Ensure no unneeded items (e.g., d, e, x, y) are added
4. **Seal the box**: Call `seal()` after confirming exactly 4 items (a, b, c, f)

## Cautions
- Do not add items not specified by the attribute rules
- Ensure exactly one unit of each required item is packed
- Reserve one call for sealing (total 4 pack calls + 1 seal call = 5 calls)
- Avoid packing items like d, e, x, y unless explicitly required by other attributes

Current observations and environment feedback always override this skill.