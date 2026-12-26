# Gift-Box Conditional Pack

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules based on order attributes, focusing on gift_wrap being true.

## Possible Strategies
Use the conditional-item-inclusion logic to determine required items. Since only gift_wrap is true in this order, include Decorative ribbon (e). Avoid adding any other items not explicitly required by attributes.

## Retrieved Lessons
- conditional-item-inclusion: When gift_wrap is true, include Decorative ribbon (e).
- multi-select-gb01-r18: Gift-wrap-specific rules confirm e should be included when gift_wrap is true.

## Execution Checklist
1. Check if gift_wrap is true (it is).
2. Pack one unit of Decorative ribbon (e) using pack("e").
3. Ensure no other items are added (a, b, c, d, f, x, y are not required here).
4. Seal the box with seal() after confirming exactly one unit of e is present.

## Cautions
- Do not assume item requirements based on names alone; strictly follow attribute-driven rules.
- Verify no extra items are added beyond what conditional logic dictates.
- If gift_wrap were false, no items would be required, but that is not the case here.

Current observations and environment feedback always override this skill.