# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing based on order attributes (birthday, first_order, gift_wrap) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Use core gift wrapping requirements when gift_wrap is true
2. Add birthday-specific items when birthday is true
3. Add first_order-specific items when first_order is true
4. Avoid including items not explicitly required by policy
5. Seal only when the box contains exactly the required items

## Retrieved Lessons
- gift-wrap-required-items: Core gift wrapping items (a, b, e) are required when gift_wrap is true, but this policy applies when gift_wrap is false
- multi-select-gb04-r15: When gift_wrap is false and first_order is true, include d (Tasting sample), b (Cookies), and a (Tea)
- multi-select-gb04-r20: Birthday cards (c) are required when birthday is true
- multi-select-gb04-r01: First_order requires a (Tea) and b (Cookies) when gift_wrap is false

## Execution Checklist
- [ ] Confirm current profile: birthday=true, first_order=true, gift_wrap=false
- [ ] Pack item a (Tea) - required for first_order
- [ ] Pack item b (Cookies) - required for first_order
- [ ] Pack item c (Birthday card) - required for birthday
- [ ] Pack item d (Tasting sample) - required for first_order when gift_wrap is false
- [ ] Verify box contains exactly [a, b, c, d] with no extras
- [ ] Call seal() when all required items are packed

## Cautions
- Do not include items not explicitly required by the policy (e.g., e, f, x, y)
- Avoid duplicating items already included through multiple conditions
- Ensure no items are omitted from the box
- Reserve one call to seal the box after confirming all required items are included

Current observations and environment feedback always override this skill.