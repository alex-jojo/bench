# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes (courier, first_order, etc.) using a reusable policy for item selection.

## Possible Strategies
Evaluate order attributes to determine required items using conditional logic, then pack each required item exactly once before sealing the box.

## Retrieved Lessons
- Use order attributes to determine item inclusion rules: courier requires extra cushioning pad (f), first_order requires Tea (a) and Cookies (b)
- Apply profile-specific conditional logic for courier and first_order attributes
- Verify item requirements against current order profile (courier: true, first_order: true, birthday: false, gift_wrap: false)

## Execution Checklist
1. Check order attributes: courier (true), first_order (true)
2. Pack item a (Tea) for first_order
3. Pack item b (Cookies) for first_order
4. Pack item f (Extra cushioning pad) for courier
5. Confirm no other items are required (birthday: false, gift_wrap: false)
6. Seal the box when all required items are packed (a, b, f)

## Cautions
- Do not assume item requirements based on names alone (e.g., "Birthday card" is not needed here)
- Courier delivery specifically requires extra cushioning pad (f)
- First_order includes welcome items (a, b) not present in repeat orders
- Gift_wrap status (false) does not affect ribbon/box requirements in this case

Current observations and environment feedback always override this skill.