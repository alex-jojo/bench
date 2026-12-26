# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (courier, gift_wrap, member) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Check order attributes: courier=true, gift_wrap=true, member=true
2. Pack required items based on attribute conditions:
   - Always include `e` (Decorative ribbon) when `gift_wrap` is true
   - Always include `f` (Extra cushioning pad) when `courier` is true
   - Include `a` (Tea) and `b` (Cookies) when `member` is true
3. Seal the box only after confirming exactly one unit of each required item

## Retrieved Lessons
- **pack-f-if-courier**: Courier delivery requires extra cushioning pad (`f`)
- **multi-select-gb09-r02**: Member status requires tea (`a`) and cookies (`b`)
- **multi-select-gb09-r11**: Gift wrapping requires decorative ribbon (`e`)

## Execution Checklist
- **Check courier status**: If true, pack `f` (Extra cushioning pad)
- **Check gift_wrap status**: If true, pack `e` (Decorative ribbon)
- **Check member status**: If true, pack `a` (Tea) and `b` (Cookies)
- **Verify box contents**: Ensure exactly one unit of each required item (`a`, `b`, `e`, `f`)
- **Seal the box**: Call `seal()` when all required items are included and no extras exist

## Cautions
- Do not include items not explicitly required by attributes (e.g., `c`, `d`, `x`, `y`)
- Avoid adding extra units of required items
- Verify attribute conditions before packing
- Reserve one call to seal the box after all required items are packed

Current observations and environment feedback always override this skill.