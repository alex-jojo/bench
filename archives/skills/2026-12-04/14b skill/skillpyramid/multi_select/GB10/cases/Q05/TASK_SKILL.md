# Gift Box Policy Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on customer profile attributes (birthday, gift_wrap, member) using verified packing rules.

## Possible Strategies
1. Evaluate items against conditional rules from verified skills
2. Prioritize items explicitly tied to confirmed attributes
3. Avoid including items without clear inclusion criteria

## Retrieved Lessons
- **multi-select-gb10-r18**: Birthday card (c) is required when `birthday: true`
- **multi-select-gb10-r13**: Decorative ribbon (e) is required when `gift_wrap: true`
- **multi-select-gb10-r01**: Cookies (b) are required when `gift_wrap: true` or `first_order: true`

## Execution Checklist
1. Confirm `birthday: true` → pack item c (Birthday card)
2. Confirm `gift_wrap: true` → pack item e (Decorative ribbon)
3. Confirm `gift_wrap: true` → pack item b (Cookies)
4. Validate no other items have explicit inclusion rules for current attributes
5. Seal box when exactly one unit of c, e, and b are present

## Cautions
- Do not assume items are required unless explicitly tied to attributes
- Avoid including items like a (Tea), d (Tasting sample), or x (Brand sticker) without verified rules
- Verify all packing rules are fully satisfied before sealing

Current observations and environment feedback always override this skill.