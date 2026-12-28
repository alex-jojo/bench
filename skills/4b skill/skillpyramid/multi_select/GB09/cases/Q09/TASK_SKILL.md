# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box.

## Possible Strategies
1. Identify required items by checking which shelf items are required by at least one of the order attributes (birthday, courier, first order, gift wrap, member).
2. Pack each required item once using the `pack(item)` command.
3. Seal the box after all required items are packed using the `seal()` command.

## Retrieved Lessons
- Required items are determined by order attributes (e.g., birthday card for birthday, ribbon for gift wrap/courier).
- Member status and first order may require brand stickers or other branded items.
- Courier delivery may require cushioning or decorative elements.

## Execution Checklist
- Check order attributes: birthday, courier, first order, gift wrap, member.
- Identify required items: birthday card (c), ribbon (e), cushioning pad (f), brand sticker (x), tea (a), cookies (b), coaster (y).
- Pack each required item once: `pack("a")`, `pack("b")`, `pack("c")`, `pack("e")`, `pack("f")`, `pack("x")`, `pack("y")`.
- Seal the box: `seal()`.

## Cautions
- Only pack items required by at least one attribute.
- Do not pack unneeded items or extra copies.
- Ensure the box contains exactly one unit of each required item before sealing.
Current observations and environment feedback always override this skill.