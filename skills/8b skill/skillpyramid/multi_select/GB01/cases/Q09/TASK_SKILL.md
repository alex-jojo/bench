# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like birthday, gift wrapping, and customer status.

## Possible Strategies
1. **Evaluate attributes**: Check `birthday`, `gift_wrap`, `first_order`, `member`, and `courier` values.
2. **Conditional inclusion**:
   - Pack `c` (Birthday card) if `birthday`=true
   - Pack `e`/`f` (Ribbon/Padding) if `gift_wrap`=true
   - Pack `a`/`b` (Tea/Cookies) if `first_order`=true
   - Pack `b`/`a` (Cookies/Tea) if `member`=true
   - Pack `f` (Padding) if `courier`=true
3. **Avoid extras**: Ensure no unneeded items are added
4. **Seal** the box only after confirming exact item counts match required rules

## Retrieved Lessons
- **Birthday card (c)**: Required when `birthday` is true (R02, R12)
- **Decorative ribbon (e)**: Required when `gift_wrap` is true (R16, R12)
- **Tasting sample (d)**: Required when `gift_wrap` is true (R16)
- **Tea (a) and Cookies (b)**: Required when `first_order` is true (R02, R11)
- **Extra cushioning pad (f)**: Required when `courier` is true (R02, R08)

## Execution Checklist
- **Check attributes**: Confirm `birthday`, `gift_wrap`, `first_order`, `member`, and `courier` values
- **Pack required items**:
  - `pack("c")` if birthday is true
  - `pack("e")` and `pack("f")` if gift_wrap is true
  - `pack("a")` and `pack("b")` if first_order is true
  - `pack("b")` if member is true
  - `pack("f")` if courier is true
- **Verify contents**: Ensure box contains exactly `c`, `e`, `f`, `a`, `b` (no extras)
- **Seal** when box contains exactly one unit of each required item

## Cautions
- **Avoid extras**: Do not add items not explicitly required by attributes
- **Attribute priority**: Follow exact attribute-to-item mappings from historical patterns
- **No removal**: Cannot remove items once packed
- **Exact counts**: Must include exactly one unit of every required item

Current observations and environment feedback always override this skill.