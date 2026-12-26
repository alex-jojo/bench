# Gift Box Condition Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items from the shelf should be included in the gift box based on the order's attribute flags and the gift wrap requirement.

## Possible Strategies
Evaluate shelf items against order attributes using conditional logic from retrieved skills, prioritizing gift wrap requirements. Confirm no conflicting attributes disqualify items.

## Retrieved Lessons
- **conditional-gift-item-inclusion**: Standard gift item inclusion based on order attributes. Items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) are conditionally included based on birthday, gift_wrap, and courier attributes.
- **multi-select-gb05-r15**: For profiles with `first_order: true`, `member: true`, and `birthday: false`, items a, b, and d are required. Not applicable here as first_order is false.
- **multi-select-gb05-r05**: For Profile-30, items b and d are conditionally included based on first_order and gift_wrap. Not applicable here as first_order is false.

## Execution Checklist
1. Confirm the order attributes: `birthday: false`, `member: false`, `first_order: false`, `gift_wrap: true`, `courier: false`.
2. Apply conditional-gift-item-inclusion logic:
   - `birthday: false` → exclude item c (Birthday card)
   - `gift_wrap: true` → include item e (Decorative ribbon)
   - `courier: false` → exclude item f (Extra cushioning pad)
3. Verify no other items are required based on other attributes (none are true).
4. Pack exactly one unit of item e.
5. Seal the box after confirming only item e is present.

## Cautions
- Avoid assuming item requirements beyond gift_wrap when other attributes are false.
- Ensure exactly one unit of each required item is packed before sealing.
- Do not include items like a, b, d, x, or y unless their specific conditions are met (not the case here).

Current observations and environment feedback always override this skill.