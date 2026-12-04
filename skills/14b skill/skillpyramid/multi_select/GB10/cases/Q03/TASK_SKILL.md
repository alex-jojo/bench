# Gift Box Packing Policy for Atomic Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with exactly one unit of each required item based on order attributes (birthday, first_order, member) and the fixed store policy.

## Possible Strategies
1. Use atomic conditional checks for each shelf item against the order attributes
2. Apply rules from retrieved skills that explicitly tie items to profile attributes
3. Avoid adding items not confirmed by the policy or historical records

## Retrieved Lessons
- **multi-select-gb10-r18** confirms birthday cards (c) are required when `birthday: true` and cookies (b) when `first_order: true` or `gift_wrap: true`
- **multi-select-gb10-r01** shows tasting samples (d) are required when `first_order: true`
- **multi-select-gb10-r13** validates exact unit counts for required items

## Execution Checklist
1. Check if `birthday: true` → pack item c (Birthday card)
2. Check if `first_order: true` → pack item b (Cookies) and item d (Tasting sample)
3. Verify no other items are required based on current attributes (gift_wrap: false, courier: false, member: true has no confirmed item rules)
4. Pack each required item exactly once (order unrestricted)
5. Seal the box only when all required items are present and no extras are added

## Cautions
- Do not assume item requirements beyond explicit rules in retrieved skills
- Verify that member status (true) has no additional packing requirements (no evidence in historical records)
- Avoid including unconfirmed items like a (Tea) or y (Coaster) which showed no clear necessity in historical attempts
- Ensure exactly one unit of each required item is packed before sealing

Current observations and environment feedback always override this skill.