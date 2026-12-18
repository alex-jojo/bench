# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, member, courier) and ensure exact item counts before sealing.

## Possible Strategies
1. Apply unified rules to identify required items based on order attributes
2. Verify shelf inventory matches required items
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- Always include 'f' (Extra cushioning pad) when courier is true
- Include 'x' (Brand sticker) and 'y' (Coaster) when member is true
- Add 'c' (Birthday card) when birthday is true
- Include 'a' (Tea) and 'b' (Cookies) when member is true
- Avoid 'e' (Ribbon) when gift_wrap is false

## Execution Checklist
- Check if courier is true → pack 'f'
- Check if member is true → pack 'x' and 'y'
- Check if birthday is true → pack 'c'
- Check if member is true → pack 'a' and 'b'
- Confirm no other items are packed
- Reserve one call to seal the box

## Cautions
- Ensure no items are added beyond those explicitly required by attributes
- Verify shelf inventory matches required items before packing
- Do not include 'e' (Ribbon) when gift_wrap is false
- Confirm the box contains exactly one unit of each required item before sealing

Current observations and environment feedback always override this skill.