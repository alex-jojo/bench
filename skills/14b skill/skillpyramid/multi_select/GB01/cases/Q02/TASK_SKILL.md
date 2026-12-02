# Gift Box Profile-Based Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing with profile-based rules for birthday and first-order customers

## Possible Strategies
Evaluate shelf items against order attributes (birthday, first_order) using fixed policy rules that conditionally require items based on up to two attributes. Pack exactly one unit of each required item before sealing.

## Retrieved Lessons
- multi-select-gb01-r20: Profile-specific rules for first-order deliveries require Tea (a) and Cookies (b) when first_order is true
- multi-select-gb01-r09: Birthday attribute triggers inclusion of Birthday card (c)
- multi-select-gb01-r04: Core rules automatically include item c when birthday is true

## Execution Checklist
1. Confirm order attributes: birthday=true, first_order=true, courier=false, gift_wrap=false
2. Pack **a (Tea)** and **b (Cookies)** based on first_order=true (per multi-select-gb01-r20)
3. Pack **c (Birthday card)** based on birthday=true (per core rules in multi-select-gb01-r09)
4. Verify no other items are required: 
   - gift_wrap=false → no Decorative ribbon (e)
   - courier=false → no Extra cushioning pad (f)
5. Seal the box after adding exactly one unit of a, b, and c

## Cautions
- Must strictly follow policy rules without assuming unstated item requirements
- Cannot infer rules from retrieved skill names alone
- Must avoid adding items not explicitly required by attributes
- Verify courier and gift_wrap attributes are false to prevent accidental inclusion of f and e

Current observations and environment feedback always override this skill.