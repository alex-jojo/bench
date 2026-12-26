# Gift Box Packing for Profile-12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The packing decision is based on the profile attributes: birthday, member, and first_order.

## Possible Strategies
1. **Evaluate each shelf item against the profile attributes** to determine if it is required.
2. **Pack one unit of each required item** using the `pack(item)` tool.
3. **Seal the box** only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb11-r20**: For first-time member orders, items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are required if `first_order` and `member` are true.
- **multi-select-gb11-r16**: Items `a`, `b`, and `d` are required if `first_order` is true and `gift_wrap` is true.
- **multi-select-gb11-r08**: Items `a` and `b` are required if `first_order` is true, and `c` (Birthday card) is required if `birthday` is true.

## Execution Checklist
- **Check if `a` (Tea) is required**: Yes, because `first_order` is true.
- **Check if `b` (Cookies) is required**: Yes, because `first_order` is true.
- **Check if `c` (Birthday card) is required**: Yes, because `birthday` is true.
- **Check if `d` (Tasting sample) is required**: Yes, because `first_order` is true and `member` is true.
- **Pack `a`, `b`, `c`, and `d`** using the `pack(item)` tool.
- **Seal the box** only after confirming it contains exactly one unit of each required item (`a`, `b`, `c`, `d`) and no other items.

## Cautions
- Ensure no extra items are added to the box.
- Verify that all required items are included before sealing.
- Do not exceed the allowed number of calls (12).
- If `gift_wrap` or other attributes are true, ensure they do not override the required items.
- Current observations and environment feedback always override this skill.