# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (birthday, first_order, gift_wrap, courier, member) to determine required items and ensure proper sealing.

## Possible Strategies
1. Evaluate boolean attributes to determine required items
2. Pack items based on attribute conditions (up to two attributes per item)
3. Seal the box only when it contains exactly one unit of every required item and no others

## Retrieved Lessons
- **"gift-packing-based-on-order-attributes"**: Abstract skill for gift packing using boolean order attributes to determine item inclusion and sealing
- **"multi-select-gb02-r12"**: Pack and Seal Gift Box for First Order with Courier Delivery
- **"multi-select-gb02-r02"**: Gift Packing Based on Order Attributes

## Execution Checklist
1. **Check birthday status**: If true, pack `c` (Birthday card)
2. **Verify courier delivery**: If true, pack `f` (Extra cushioning pad) and `y` (Coaster)
3. **Confirm first order**: If true, pack `a` (Tea) and `b` (Cookies)
4. **Validate gift wrap**: If true, pack `e` (Decorative ribbon)
5. **Check member status**: If true, ensure no additional items are required beyond attribute-based decisions
6. **Pack items**: Call `pack(a)`, `pack(b)`, `pack(c)`, `pack(e)`, `pack(f)`, `pack(y)`
7. **Seal box**: Call `seal()` only after all required items are packed once and no extras are included

## Cautions
- Fixed packing policy may override attribute-based decisions
- Verify all required items are included before sealing
- Current observations and environment feedback always override this skill