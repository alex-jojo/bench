# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, first_order, gift_wrap, member, courier) and seal the box.

## Possible Strategies
1. Evaluate order attributes to determine required items
2. Pack one unit of each required item
3. Seal the box after verification

## Retrieved Lessons
- For `first_order == true` and `birthday == true`, include items a (Tea), b (Cookies), c (Birthday card), and d (Tasting sample)
- Exclude items e (Decorative ribbon) when `gift_wrap == false`
- Do not include item y (Coaster) under these conditions
- Ensure no extra items are added to the box

## Execution Checklist
- Check order attributes: birthday=true, first_order=true, gift_wrap=false, member=true, courier=false
- Pack item a (Tea) for first_order=true
- Pack item b (Cookies) for first_order=true
- Pack item c (Birthday card) for birthday=true
- Pack item d (Tasting sample) for first_order=true
- Verify box contains exactly items a, b, c, d
- Call seal() when box contains exactly one unit of each required item and no others

## Cautions
- Do not include item y (Coaster) when gift_wrap is false
- Avoid adding extra items beyond a, b, c, d
- Ensure no item is packed more than once
- Seal only after verifying correct composition
Current observations and environment feedback always override this skill.