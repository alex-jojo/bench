# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like birthday, gift wrapping, and customer status.

## Possible Strategies
1. **Evaluate attributes**: Check `birthday`, `gift_wrap`, `first_order`, `member`, and `courier` values.
2. **Conditional inclusion**:
   - Pack `c` (Birthday card) if `birthday`=true
   - Pack `d` (Tasting sample) always
   - Pack `a` (Tea) if `first_order`=true
   - Pack `b` (Cookies) if `member`=true
   - Pack `f` (Padding) if `courier`=true
3. **Avoid extras**: Ensure no unneeded items are added
4. **Seal** the box only after confirming exact item counts match required rules

## Retrieved Lessons
- **Birthday card (c)**: Required when `birthday`=true (confirmed by multiple trajectories)
- **Tasting sample (d)**: Always included in successful boxes (historical patterns)
- **Tea (a)**: Required for `first_order`=true (trajectory R11)
- **Cookies (b)**: Required for `member`=true (trajectory R11)
- **Padding (f)**: Required for `courier`=true (trajectory R08)
- **Ribbon (e)**: Never included when `gift_wrap`=false (trajectory R06)

## Execution Checklist
1. **Check attributes**: Confirm `birthday`=true, `first_order`=true, `member`=true, `gift_wrap`=false, `courier`=false
2. **Pack required items**:
   - `pack("c")` for birthday
   - `pack("d")` always
   - `pack("a")` for first_order
   - `pack("b")` for member
3. **Verify counts**: Ensure exactly one unit of each required item (a, b, c, d)
4. **Seal** when box contains only required items

## Cautions
- Avoid adding extra items like `e` (ribbon) when `gift_wrap`=false
- Do not include `f` (padding) when `courier`=false
- Confirm all required items are included before sealing
- Historical patterns show `d` (tasting sample) is always required

Current observations and environment feedback always override this skill.