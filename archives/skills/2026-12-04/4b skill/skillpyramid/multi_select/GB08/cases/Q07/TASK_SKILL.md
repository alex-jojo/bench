# Courier Gift Wrap Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for courier delivery with gift wrap based on order attributes. The box must contain exactly one unit of each required item and no other items.

## Possible Strategies
1. Identify required items using courier and gift_wrap attributes
2. Pack exactly one unit of each required item
3. Seal the box when complete

## Retrieved Lessons
- Courier delivery requires cushioning and branding items (f, x)
- Gift wrap requires decorative elements (e)
- Always check attribute values before packing
- Ensure exactly one unit per required item
- Reserve final call for seal()

## Execution Checklist
Check order attributes:
- Courier: true → require cushioning pad (f) and brand sticker (x)
- Gift wrap: true → require decorative ribbon (e)

Pack required items:
1. pack("e")  # Decorative ribbon for gift wrap
2. pack("f")  # Extra cushioning pad for courier
3. pack("x")  # Brand sticker for courier
4. pack("a")  # Tea (always required for courier)
5. pack("b")  # Cookies (always required for courier)

Seal the box:
seal()

## Cautions
- Do not pack items not required by attributes
- Ensure exactly one unit per required item
- Do not add extra items
- Reserve final call for seal()
- Current observations and environment feedback always override this skill