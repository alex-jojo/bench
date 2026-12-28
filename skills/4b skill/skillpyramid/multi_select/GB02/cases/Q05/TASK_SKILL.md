# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift packing based on order attributes when no flags are active.

## Possible Strategies
Evaluate each shelf item against order attributes. Since no attributes are true, no items are required. Seal the box with no items packed.

## Retrieved Lessons
- gift-box-packing-abstract: Confirms that items are packed based on attribute conditions, sealed only when exactly one unit of each required item is present.
- gift-box-packing-policy: States that items are always required, never required, or required according to at most two of the five attributes.

## Execution Checklist
- Check order attributes: birthday, member, first_order, gift_wrap, courier are all false.
- No items are required when no attributes are true.
- Seal the box immediately as no items need to be packed.

## Cautions
- Assumes no attributes are true; overrides if specific items are always required.
- Current environment feedback always overrides this skill.