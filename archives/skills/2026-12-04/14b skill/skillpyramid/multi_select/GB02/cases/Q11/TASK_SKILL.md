# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack required items based on order attributes (courier, gift wrap, member) and fixed store policy, then seal the box.

## Possible Strategies
Use retrieved skills to determine items required by gift_wrap (decorative ribbon) and courier (cushioning pad) attributes, then pack tea and cookies for courier delivery, and seal box.

## Retrieved Lessons
- **pack-decorative-ribbon-and-cushioning-pad**: Decorative ribbon (e) is required when gift_wrap is true, cushioning pad (f) is required when courier is true.
- **multi-select-gb02-r06**: Tea (a) and cookies (b) are required when courier is true.

## Execution Checklist
1. Confirm gift_wrap is true: Pack decorative ribbon (e)
2. Confirm courier is true: Pack extra cushioning pad (f) and tea (a), cookies (b)
3. Ensure no other items are packed (c, d, x, y not required for current profile)
4. Call seal() when all required items (a, b, e, f) are packed once each

## Cautions
- Do not pack extra copies of any item
- Verify attribute conditions (gift_wrap, courier) before packing
- Reserve final call for sealing
- Ensure no items outside the required set (a, b, e, f) are added

Current observations and environment feedback always override this skill.