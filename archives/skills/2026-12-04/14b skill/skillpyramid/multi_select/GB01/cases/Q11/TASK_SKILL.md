# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (courier, gift_wrap, member) and pack them exactly once before sealing.

## Possible Strategies
1. Use core-packing-rules to handle conditional inclusions for gift_wrap (e) and courier (f)
2. Apply member-specific rules to include a (Tea) and b (Cookies)
3. Verify no extraneous items are added

## Retrieved Lessons
- **core-packing-rules**: Automatically includes e (Decorative ribbon) when gift_wrap is true, and f (Extra cushioning pad) when courier is true
- **multi-select-gb01-r03**: Adds a (Tea) and b (Cookies) when member is true
- **multi-select-gb01-r15**: Confirms courier requires f (Extra cushioning pad)

## Execution Checklist
1. Confirm order attributes: member=true, gift_wrap=true, courier=true
2. Pack e (Decorative ribbon) via core-packing-rules (gift_wrap=true)
3. Pack f (Extra cushioning pad) via core-packing-rules (courier=true)
4. Pack a (Tea) and b (Cookies) due to member=true
5. Verify box contains exactly [a, b, e, f] with no duplicates or extraneous items
6. Seal when all required items are packed

## Cautions
- Do not include c (Birthday card) as birthday=false
- Do not include d, x, y as they are not required by any active rules
- Ensure only one unit of each required item is packed
- Confirm member-specific items (a, b) are only added when member=true

Current observations and environment feedback always override this skill.