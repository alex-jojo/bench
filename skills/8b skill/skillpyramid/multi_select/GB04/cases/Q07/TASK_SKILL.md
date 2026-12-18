# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the exact set of shelf items required for gift wrapping based on order attributes and pack them before sealing the box.

## Possible Strategies
1. Confirm `gift_wrap` is true to activate base gift wrapping requirements
2. Add `c` (Birthday card) when `birthday` is true
3. Avoid adding extra items not specified in the policy
4. Seal only after verifying exactly one unit of each required item

## Retrieved Lessons
- When `gift_wrap` is true, always pack `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon) as base items
- When `birthday` is true, add `c` (Birthday card) as an additional item
- Never include items like `d`, `f`, `x`, or `y` unless explicitly required by other conditions
- First order status does not affect item requirements in this policy

## Execution Checklist
- Check `gift_wrap` status (must be true for this task)
- Pack `a` (Tea) - required for gift wrapping
- Pack `b` (Cookies) - required for gift wrapping
- Pack `e` (Decorative ribbon) - required for gift wrapping
- If `birthday` is true, pack `c` (Birthday card)
- Verify box contains exactly: `a`, `b`, `e`, and `c` (4 items)
- Call seal() only when box meets above criteria

## Cautions
- Do not add extra items beyond those explicitly listed
- Ensure exactly one unit of each required item is packed
- Sealing fails if any required item is missing or extra items are present
- This policy does not account for membership status affecting requirements
Current observations and environment feedback always override this skill.