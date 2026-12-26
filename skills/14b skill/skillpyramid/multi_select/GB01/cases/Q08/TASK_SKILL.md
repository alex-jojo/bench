# Conditional Birthday Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for birthday orders according to the store's fixed policy, ensuring exactly one unit of required items is included.

## Possible Strategies
Evaluate each shelf item against the birthday attribute and include exactly one unit of items required by the store's policy for birthday orders. Prioritize conditional-item-inclusion logic for birthday-triggered items.

## Retrieved Lessons
- conditional-item-inclusion: Provides atomic logic for conditional item selection based on order attributes. Specifically, includes item `c` (Birthday card) when `birthday` is true.
- multi-select-gb01-r18: Demonstrates that birthday-triggered orders require `c` (Birthday card) and avoids including `a`/`b` unless explicitly confirmed by other examples.
- multi-select-gb01-r12: Confirms `c` is included for birthday and shows conditional logic for other attributes (gift_wrap, courier) which are not active here.

## Execution Checklist
1. Check if `birthday` is true (it is in this case).
2. Pack one unit of `c` (Birthday card) using the `pack("c")` action.
3. Verify no other items are required based on current order attributes (gift_wrap and courier are false, first_order and member are false).
4. Avoid including `a` (Tea) or `b` (Cookies) due to uncertainty and lack of explicit requirements.
5. Seal the box using `seal()` when exactly one unit of required items is present.

## Cautions
- Do not assume item requirements based on item names alone. Only include items explicitly required by the store's policy.
- Verify that exactly one unit of each required item is packed (no extras, no missing items).
- Avoid including items like `a`/`b` unless explicitly required by the order attributes or confirmed by other examples.

Current observations and environment feedback always override this skill.