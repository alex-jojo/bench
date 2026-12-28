# Pack Gift Items Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the order based on the customer's profile attributes (birthday, member) and seal the box.

## Possible Strategies
1. Identify required items based on order attributes:
   - Birthday: Include birthday card (c)
   - Member: Include brand sticker (x) and tea (a), cookies (b)
2. Pack one unit of each required item
3. Seal the box when exactly one unit of each required item is present

## Retrieved Lessons
- Use attribute-driven policy to determine required items
- Only pack items explicitly required by the order attributes
- Seal the box when all required items are packed once

## Execution Checklist
- Check if birthday is true (requires birthday card `c`)
- Check if member is true (requires brand sticker `x`, tea `a`, cookies `b`)
- Pack one unit of each required item (`a`, `b`, `c`, `x`)
- Seal the box after packing all required items

## Cautions
- Do not pack items not explicitly required by the attributes
- Ensure only one unit of each required item is packed
- Verify the box contains exactly the required items before sealing
- Current observations and environment feedback always override this skill