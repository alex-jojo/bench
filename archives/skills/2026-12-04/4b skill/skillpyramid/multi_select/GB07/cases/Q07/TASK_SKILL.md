# Gift Packing Attribute Combinations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for courier delivery with gift wrapping

## Possible Strategies
1. Identify items required by gift_wrap or courier attributes
2. Pack exactly one unit of each required item
3. Seal the box when all required items are packed

## Retrieved Lessons
- For courier delivery with gift wrap, required items include decorative ribbon (e), cushioning pad (f), and brand sticker (x)
- Avoid packing items not required by the current attributes
- Ensure exactly one unit of each required item

## Execution Checklist
- Check if gift_wrap is true (current value: true)
- Check if courier is true (current value: true)
- Pack decorative ribbon (e) if gift_wrap is true
- Pack cushioning pad (f) if courier is true
- Pack brand sticker (x) if courier is true
- Seal the box when all required items are packed

## Cautions
- Do not pack items not required by the current attributes
- Ensure exactly one unit of each required item
- Current observations and environment feedback always override this skill