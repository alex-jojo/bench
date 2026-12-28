# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Identify required items using order attributes (first_order, courier, etc.)
2. Pack one unit of each required item
3. Seal the box when all required items are packed

## Retrieved Lessons
- First_order and courier delivery may require specific items
- Gift wrapping and birthday attributes influence item selection
- Policy requires exactly one unit per required item

## Execution Checklist
- Check order attributes: first_order=true, courier=true
- Identify required items based on attributes
- Pack each required item once
- Seal box when all required items are packed

## Cautions
- Only pack items explicitly required by attributes
- Do not add extra items
- Ensure exactly one unit per required item
- Current observations override skill recommendations

Current observations and environment feedback always override this skill.