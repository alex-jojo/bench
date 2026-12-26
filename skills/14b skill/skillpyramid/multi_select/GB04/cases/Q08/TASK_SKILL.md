# Gift Box Policy for Courier Delivery (Member Profile)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing under courier delivery for store members based on the store's fixed policy.

## Possible Strategies
1. Evaluate items against policy rules using current profile attributes (courier=true, member=true, birthday=false, first_order=false, gift_wrap=false)
2. Prioritize rules from retrieved skills that explicitly mention member/courier combinations
3. Confirm item requirements through cross-referenced evidence from multiple trajectories

## Retrieved Lessons
- From multi-select-gb04-r02: When member=true and first_order=false, items a (Tea) and b (Cookies) are required
- From multi-select-gb04-r04: When courier=true, item f (Extra cushioning pad) is required
- From multi-select-gb04-r14: When birthday=false, item c (Birthday card) is not required
- From multi-select-gb04-r02: When gift_wrap=false, item e (Decorative ribbon) is not required

## Execution Checklist
1. Pack one unit of **a (Tea)** based on member=true and first_order=false (from r02)
2. Pack one unit of **b (Cookies)** based on member=true and first_order=false (from r02)
3. Pack one unit of **f (Extra cushioning pad)** based on courier=true (from r04)
4. Exclude **c (Birthday card)** as birthday=false (from r14)
5. Exclude **e (Decorative ribbon)** as gift_wrap=false (from r02)
6. Seal the box only when exactly one unit of a, b, and f are present with no other items

## Cautions
- Do not assume item requirements based on item names (e.g., "Birthday card" is not required when birthday=false)
- Verify all rules against multiple trajectories to avoid overgeneralizing from single examples
- The policy may require items not intuitively linked to profile attributes
- Always check for conflicting rules across different retrieved skills

Current observations and environment feedback always override this skill.